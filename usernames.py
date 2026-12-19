import requests, random, string, os, re, time, datetime

WEBHOOK = os.environ.get("WEBHOOK", "")
MINLEN = int(os.environ.get("MINLEN", "4"))
MAXLEN = int(os.environ.get("MAXLEN", "4"))

URL = "https://discord.com/api/v9/unique-username/username-attempt-unauthed"
H = {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}
ALNUM = string.ascii_lowercase + string.digits
PUNCT = "._"
POOL = ALNUM + PUNCT

def log(s):
    with open("names.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.datetime.now():%Y-%m-%d %H:%M:%S}] {s}\n")
    print(s, flush=True)

def send(s):
    if not WEBHOOK:
        return
    try:
        requests.post(WEBHOOK, json={"content": s}, timeout=10)
    except Exception as e:
        print("wh", e, flush=True)

def gen():
    n = random.randint(MINLEN, MAXLEN)
    while True:
        s = []
        for i in range(n):
            pool = ALNUM if i in (0, n - 1) else POOL
            s.append(random.choice(pool))
        u = "".join(s)
        if u[0] in PUNCT or u[-1] in PUNCT:
            continue
        if re.search(r"[._]{2}", u):
            continue
        return u

send("username bot started")

while True:
    u = gen()
    try:
        r = requests.post(URL, json={"username": u}, headers=H, timeout=10)
        if r.status_code == 429:
            time.sleep(float(r.json().get("retry_after", 3)) + 0.5)
            continue
        if r.status_code != 200:
            log(f"HTTP {r.status_code} {u}")
            time.sleep(2)
            continue
        if r.json().get("taken") is False:
            log("FREE " + u)
            send(f"🆓 **اسم حر:** `{u}`")
            open("free.txt", "a").write(u + "\n")
        else:
            log("taken " + u)
    except Exception as e:
        log("ERR " + str(e))
        time.sleep(2)
    time.sleep(1.2)
