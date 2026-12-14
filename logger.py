import subprocess, sys, json, os, urllib.request

WEBHOOK = os.environ.get("WEBHOOK", "")

def send(t):
    if not WEBHOOK:
        return
    req = urllib.request.Request(WEBHOOK, data=json.dumps({"content": t[:1900]}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    try:
        urllib.request.urlopen(req, timeout=15)
    except Exception as e:
        print(e)

p = subprocess.Popen([sys.executable, "-u", "decoded.py"], stdin=subprocess.PIPE,
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    encoding="utf-8", errors="replace")

out, _ = p.communicate(input="", timeout=90)
print(out)
for i in range(0, len(out), 1800):
    send(out[i:i+1800])
send("=== END ===")
