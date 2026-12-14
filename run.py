import builtins, runpy, os

answers = [a for a in os.environ.get("ANSWERS", "").split("|") if a != ""]
idx = 0

def fake_input(prompt=""):
    global idx
    val = answers[idx] if idx < len(answers) else (answers[-1] if answers else "")
    idx += 1
    print(f"{prompt}{val}", flush=True)
    return val

builtins.input = fake_input
runpy.run_path("decoded.py", run_name="__main__")
