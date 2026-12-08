"""Generate only the public Firebase Web SDK config for De Casa Nova."""
import json
import subprocess
import urllib.request
from pathlib import Path

PROJECT = "smyle-lab"
DEST = Path("public/de-casa-nova-config.json")
PUBLIC_KEYS = {"apiKey", "authDomain", "projectId", "storageBucket", "messagingSenderId", "appId", "measurementId", "databaseURL"}

def objects(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from objects(child)
    elif isinstance(value, list):
        for child in value:
            yield from objects(child)
    elif isinstance(value, str) and value.lstrip().startswith(("{", "[")):
        try:
            yield from objects(json.loads(value))
        except ValueError:
            pass

def save(config):
    if config.get("projectId") != PROJECT or not config.get("apiKey"):
        return False
    data = {key: val for key, val in config.items() if key in PUBLIC_KEYS and isinstance(val, str)}
    data.setdefault("authDomain", PROJECT + ".firebaseapp.com")
    DEST.write_text(json.dumps(data), encoding="utf-8")
    print("DE_CASA_NOVA_CONFIG=ready")
    return True

def cli(*args):
    cmd = ["npx", "--yes", "firebase-tools@14.12.1", *args, "--project", PROJECT, "--non-interactive", "--json"]
    run = subprocess.run(cmd, text=True, capture_output=True, timeout=180)
    if run.returncode:
        raise RuntimeError("Firebase CLI " + args[0] + " failed (exit " + str(run.returncode) + ")")
    return json.loads(run.stdout)

def main():
    for host in (PROJECT + ".web.app", PROJECT + ".firebaseapp.com"):
        try:
            with urllib.request.urlopen("https://" + host + "/__/firebase/init.json", timeout=15) as res:
                if save(json.load(res)):
                    return
        except Exception:
            pass
    apps = cli("apps:list", "WEB")
    ids = list(dict.fromkeys(x["appId"] for x in objects(apps) if isinstance(x.get("appId"), str) and ":web:" in x["appId"]))
    if not ids:
        # Only create if the authenticated listing succeeded and confirmed there are no web apps.
        created = cli("apps:create", "WEB", "De Casa Nova")
        ids = list(dict.fromkeys(x["appId"] for x in objects(created) if isinstance(x.get("appId"), str) and ":web:" in x["appId"]))
        if not ids:
            ids = list(dict.fromkeys(x["appId"] for x in objects(cli("apps:list", "WEB")) if isinstance(x.get("appId"), str) and ":web:" in x["appId"]))
    for app_id in ids:
        config = cli("apps:sdkconfig", "WEB", app_id)
        for obj in objects(config):
            if save(obj):
                return
    raise RuntimeError("No usable Web SDK config found")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Keep the existing games deployable; never print CLI responses or credentials.
        print("::warning::De Casa Nova config unavailable: " + type(exc).__name__ + " " + str(exc)[:200])
        raise SystemExit(1)
