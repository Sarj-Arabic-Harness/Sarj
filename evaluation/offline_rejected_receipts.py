"""Deduplicate priced, locally rejected judge responses by their provider generation ID."""

import hashlib
import json
import os
import tempfile
from decimal import Decimal


def save_rejected_receipt(folder, receipt):
    generation_id = receipt.get("id")
    cost = receipt.get("cost_usd")
    if not generation_id or cost is None:
        return
    # The provider receipt was already sanitized. Store no model output or trial identifiers.
    record = {"id": generation_id, "cost_usd": cost}
    name = hashlib.sha256(generation_id.encode()).hexdigest() + ".json"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    target = folder / name
    with tempfile.NamedTemporaryFile(mode="w", dir=folder) as tmp:
        json.dump(record, tmp, allow_nan=False)
        tmp.flush()
        try:
            os.link(tmp.name, target)
        except FileExistsError:
            if json.loads(target.read_text()) != record:
                raise ValueError("Conflicting prices for the same rejected judge generation")


def rejected_costs(folder, accepted_ids):
    costs = []
    for path in folder.glob("*.json"):
        record = json.loads(path.read_text())
        generation_id = record["id"]
        if path.stem != hashlib.sha256(generation_id.encode()).hexdigest():
            raise ValueError("Rejected judge receipt filename does not match its generation")
        if generation_id not in accepted_ids:
            amount = Decimal(str(record["cost_usd"]))
            if not amount.is_finite() or amount < 0:
                raise ValueError("Invalid rejected judge receipt cost")
            costs.append(amount)
    return costs
