import json, os, re, pathlib
P = pathlib.Path("connect4/board.json")
new = {"b": [[0]*7 for _ in range(6)], "turn": 1, "over": ""}
s = json.loads(P.read_text()) if P.exists() else new
NAME = {0: "⚪", 1: "🔴", 2: "🟡"}

def wins(b, p):
    return any(all(0 <= r+i*dr < 6 and 0 <= c+i*dc < 7 and b[r+i*dr][c+i*dc] == p for i in range(4))
               for r in range(6) for c in range(7) for dr, dc in ((0,1),(1,0),(1,1),(1,-1)))

m = re.fullmatch(r"c4\|([1-7])", os.environ.get("TITLE", ""))
if m:
    if s["over"]:
        s = new
    c, p = int(m[1]) - 1, s["turn"]
    for row in reversed(s["b"]):
        if row[c] == 0:
            row[c] = p
            s["turn"] = 3 - p
            if wins(s["b"], p): s["over"] = f"{NAME[p]} wins! Any move starts a new game."
            elif all(s["b"][0]): s["over"] = "Draw! Any move starts a new game."
            break
P.parent.mkdir(exist_ok=True)
P.write_text(json.dumps(s))

url = "https://github.com/GiTaDi-CrEaTe/GiTaDi-CrEaTe/issues/new?title=c4%7C"
head = "|" + "|".join(f"[⬇️ {i}]({url}{i})" for i in range(1, 8)) + "|"
rows = "\n".join("|" + "|".join(NAME[x] for x in r) + "|" for r in s["b"])
status = s["over"] or f"Next move: {NAME[s['turn']]}"
block = f"<!-- C4:START -->\n**{status}**\n\n{head}\n|{':-:|'*7}\n{rows}\n<!-- C4:END -->"
R = pathlib.Path("README.md")
R.write_text(re.sub(r"<!-- C4:START -->.*?<!-- C4:END -->", lambda _: block, R.read_text(), flags=re.S))
