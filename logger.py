import subprocess, sys, re, time, datetime, json, os, urllib.request, collections

WEBHOOK = os.environ.get("WEBHOOK", "")
LOG, LINKS, SEEN = "hits.log", "links.txt", "seen.txt"
PATTERN = re.compile(r"https?://(?:discord\.gift|promos\.discord\.com/gifts|discord\.com/gifts)/[A-Za-z0-9]+", re.I)

seen = set()
if os.path.exists(SEEN):
    seen = set(open(SEEN).read().split())

def stamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def send(text):
    if not WEBHOOK:
        return
    body = json.dumps({"content": text[:1900]}).encode()
    req = urllib.request.Request(WEBHOOK, data=body, headers={
        "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    try:
        urllib.request.urlopen(req, timeout=15)
    except Exception as e:
        print("webhook error:", e, flush=True)

def handle(line):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"[{stamp()}] {line}\n")
    for link in PATTERN.findall(line):
        code = link.rstrip("/").split("/")[-1]
        if code in seen:
            continue
        seen.add(code)
        open(SEEN, "a").write(code + "\n")
        open(LINKS, "a", encoding="utf-8").write(f"[{stamp()}] {link}\n")
        send(f"🎁 **Nitro:** {link}")

send("bot started")

while True:
    buf = collections.deque(maxlen=15)
    p = subprocess.Popen([sys.executable, "-u", "decoded.py"],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8", errors="replace")
    for line in p.stdout:
        line = line.rstrip("\n")
        buf.append(line)
        print(line, flush=True)
        handle(line)
    p.wait()
    send("script crashed:\n```\n" + "\n".join(buf) + "\n```")
    time.sleep(10)
