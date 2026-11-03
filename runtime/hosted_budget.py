"""Shared cross-process cost guard for explicitly priced hosted API requests.

SQLite stores accounting only, never credentials, prompts or responses. Reserve
an upper bound before dispatch. Unknown usage keeps the reservation charged;
uncached list prices deliberately overestimate cached-input charges.
"""
from contextlib import contextmanager
import json
import sqlite3
import uuid

PRICE_SOURCE = "https://developers.openai.com/api/docs/pricing"
MODEL = "gpt-4.1-mini-2025-04-14"
# Nano-USD per token at $0.40/M input and $1.60/M output.
INPUT_UNITS, OUTPUT_UNITS = 400, 1600
SCALE = 1_000_000_000


class HostedBudgetExceeded(RuntimeError):
    pass


class HostedBudget:
    def __init__(self, path):
        self.path = str(path)

    @classmethod
    def create(cls, path, max_usd):
        if not 0 < max_usd <= 5:
            raise ValueError("Hosted verification limit must be in (0, 5] USD")
        from pathlib import Path
        path = Path(path)
        if path.exists():
            raise ValueError("A budget ledger cannot overwrite a previous run")
        obj = cls(path)
        with obj.connection() as db:
            db.executescript("""CREATE TABLE settings (id INTEGER PRIMARY KEY, ceiling INTEGER, model TEXT);
                CREATE TABLE calls (id TEXT PRIMARY KEY, role TEXT, state TEXT,
                    reserved INTEGER, charged INTEGER, input_tokens INTEGER, output_tokens INTEGER);""")
            db.execute("INSERT INTO settings VALUES (1, ?, ?)", (int(max_usd * SCALE), MODEL))
        return obj

    @contextmanager
    def connection(self):
        db = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        try:
            db.execute("BEGIN IMMEDIATE")
            yield db
            if db.in_transaction:
                db.commit()
        except BaseException:
            if db.in_transaction:
                db.rollback()
            raise
        finally:
            db.close()

    def reserve(self, *, role, model, request_bytes, max_output_tokens):
        if (role not in {"agent", "simulator", "translation"} or model.removeprefix("openai/") != MODEL
                or type(request_bytes) is not int or request_bytes < 0
                or type(max_output_tokens) is not int or max_output_tokens < 1):
            raise ValueError("Request is outside the priced hosted-run contract")
        # Byte-level BPE has at most one token per UTF-8 byte. Include generous
        # fixed framing overhead; requests here are text + function schemas only.
        upper = (request_bytes + 8192) * INPUT_UNITS + max_output_tokens * OUTPUT_UNITS
        with self.connection() as db:
            ceiling, expected_model = db.execute("SELECT ceiling, model FROM settings WHERE id=1").fetchone()
            if expected_model != MODEL:
                raise ValueError("Unsupported ledger pricing model")
            charged = db.execute("SELECT COALESCE(SUM(charged),0) FROM calls").fetchone()[0]
            if charged + upper > ceiling:
                raise HostedBudgetExceeded("Hosted run spending reservation would exceed its limit")
            ticket = uuid.uuid4().hex
            db.execute("INSERT INTO calls VALUES (?, ?, 'reserved', ?, ?, NULL, NULL)", (ticket, role, upper, upper))
        return ticket

    def settle(self, ticket, input_tokens, output_tokens):
        if any(type(value) is not int or value < 0 for value in (input_tokens, output_tokens)):
            self.uncertain(ticket)
            return
        cost = input_tokens * INPUT_UNITS + output_tokens * OUTPUT_UNITS
        with self.connection() as db:
            row = db.execute("SELECT reserved, state FROM calls WHERE id=?", (ticket,)).fetchone()
            if row is None or row[1] != 'reserved':
                raise ValueError("Reservation is absent or already settled")
            if cost > row[0]:
                db.execute("UPDATE calls SET state='bound_violation', charged=?, input_tokens=?, output_tokens=? WHERE id=?", (cost, input_tokens, output_tokens, ticket))
            else:
                db.execute("UPDATE calls SET state='settled', charged=?, input_tokens=?, output_tokens=? WHERE id=?", (cost, input_tokens, output_tokens, ticket))
        if cost > row[0]:
            raise RuntimeError("Provider usage exceeded its reserved bound; stop the hosted run")

    def uncertain(self, ticket):
        with self.connection() as db:
            db.execute("UPDATE calls SET state='uncertain' WHERE id=? AND state='reserved'", (ticket,))

    def reconcile_observed(self, *, role, input_tokens, output_tokens):
        """Explicitly label known pre-guard diagnostic usage; never imply reservation."""
        if role not in {"agent", "simulator", "translation"} or any(type(x) is not int or x < 0 for x in (input_tokens, output_tokens)):
            raise ValueError("Reconciliation needs observed nonnegative token counts")
        cost = input_tokens * INPUT_UNITS + output_tokens * OUTPUT_UNITS
        with self.connection() as db:
            ticket = "reconciled-" + uuid.uuid4().hex
            db.execute("INSERT INTO calls VALUES (?, ?, 'reconciled', ?, ?, ?, ?)",
                       (ticket, role, cost, cost, input_tokens, output_tokens))
        return ticket

    def summary(self):
        with self.connection() as db:
            ceiling = db.execute("SELECT ceiling FROM settings WHERE id=1").fetchone()[0]
            rows = db.execute("SELECT role, state, COUNT(*), SUM(charged), SUM(input_tokens), SUM(output_tokens) FROM calls GROUP BY role,state").fetchall()
        return {"model": MODEL, "ceiling_usd": ceiling / SCALE, "pricing_source": PRICE_SOURCE,
                "input_usd_per_million": 0.4, "output_usd_per_million": 1.6,
                "accounting": "Uncached list-price upper estimate, not the final provider bill; uncertain requests retain their full reserve.",
                "charged_or_reserved_usd": sum(row[3] for row in rows) / SCALE,
                "groups": [{"role": r, "state": s, "calls": n, "usd": c / SCALE, "input_tokens": i, "output_tokens": o} for r,s,n,c,i,o in rows]}


def guarded_reader(reader, ledger):
    """Wrap the native team's injectable official Responses transport."""
    def read(request, timeout):
        payload = json.loads(request.data)
        ticket = ledger.reserve(role="simulator", model=payload["model"], request_bytes=len(request.data),
                                max_output_tokens=payload["max_output_tokens"])
        try:
            raw = reader(request, timeout)
            usage = json.loads(raw).get("usage") or {}
            ledger.settle(ticket, usage.get("input_tokens"), usage.get("output_tokens"))
            return raw
        except BaseException:
            ledger.uncertain(ticket)
            raise
    return read
