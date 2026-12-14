import base64, zlib, re, json, os, urllib.request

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

src = open("decoded.py", encoding="utf-8", errors="replace").read()
m = re.search(r"b'([A-Za-z0-9+/=]+)'", src)

if not m:
    send("NO MATCH\n```\n" + src[:1800] + "\n```")
else:
    code = zlib.decompress(base64.b64decode(m.group(1))).decode("utf-8", "replace")
    lines = code.split("\n")
    send("TOTAL LINES: " + str(len(lines)))
    send("=== 1-45 ===\n```\n" + "\n".join(lines[:45]) + "\n```")
    send("=== 150-240 ===\n```\n" + "\n".join(lines[149:240]) + "\n```")
    send("=== END ===")
