"""Stage the corrected remote service files locally from the pinned original replica launcher."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import tomllib

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "bundle"
PROFILE = HERE.parents[2] / "Sarj-Harness/src/sarj_harness/deployments/fanar.toml"
OUT = HERE / "serving"


def digest_args(args):
    return sha256(json.dumps(args, separators=(",", ":")).encode()).hexdigest()


def main():
    profile = tomllib.loads(PROFILE.read_text())
    specs = json.loads((BASE / "deployments.json").read_bytes())
    assert profile["model"] == specs["fanar"]["model"] and profile["revision"] == specs["fanar"]["revision"]
    options = profile["serving"]["structured_outputs"]
    assert options == {"backend": "xgrammar", "enable_in_reasoning": True}
    specs["fanar"]["serve_args"].extend(["--structured-outputs-config", json.dumps(options, separators=(",", ":"))])
    (OUT / "templates").mkdir(exist_ok=True, parents=True)
    (OUT / "deployments.json").write_text(json.dumps(specs, indent=2) + "\n")
    shutil.copyfile(BASE / "templates/fanar-native-history.jinja", OUT / "templates/fanar-native-history.jinja")
    original = (BASE / "replicas.py").read_text()
    anchor = '        return {"gpu":g,"model":model,"revision":DEPLOY[w["model"]]["revision"],"native_call":True,'
    assert original.count(anchor) == 1
    verification = '        args = json.loads(capture(["docker","inspect","--format","{{json .Args}}",cid]))\n' \
                   '        check(args == DEPLOY[w["model"]]["serve_args"],"Container serving arguments differ")\n' \
                   '        args_sha = hashlib.sha256(json.dumps(args,separators=(",",":")).encode()).hexdigest()\n'
    staged = original.replace(anchor, verification + anchor + '"serve_args_sha256":args_sha,')
    compile(staged, "replicas.py", "exec")
    (OUT / "replicas.py").write_text(staged)
    print({m: digest_args(d["serve_args"]) for m,d in specs.items()})


if __name__ == "__main__":
    main()
