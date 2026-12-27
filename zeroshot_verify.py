#!/usr/bin/env python3
import json, subprocess, sys
p = subprocess.run([sys.executable, "-m", "unittest"], capture_output=True, text=True)
out = (p.stdout + p.stderr).strip().splitlines()
msg = out[-1] if out else "no output"
print(json.dumps({"output": None, "signals": {"verdict": "passed" if p.returncode == 0 else "failed"}, "diagnostic": {"message": msg}}))
