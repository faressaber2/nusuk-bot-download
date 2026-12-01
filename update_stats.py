import json, os, urllib.request, datetime

API = "https://api.github.com/repos/faressaber2/nusuk-bot/releases?per_page=100"
req = urllib.request.Request(API, headers={"Accept": "application/vnd.github+json", "User-Agent": "nusuk-stats"})
tok = os.environ.get("GH_TOKEN")
if tok:
    req.add_header("Authorization", "Bearer " + tok)
rels = json.load(urllib.request.urlopen(req, timeout=30))
inst = bot = old = 0
for r in rels:
    for a in r.get("assets", []):
        c = int(a.get("download_count", 0))
        if r.get("tag_name") == "latest" and a["name"] == "nusuk-installer.apk":
            inst = c
        elif r.get("tag_name") == "latest" and a["name"] == "nusuk-bot.apk":
            bot = c
        else:
            old += c
st = json.load(open("stats.json"))
def d(cur, prev):
    return cur - prev if cur >= prev else cur
st["installer_total"] += d(inst, st["last_installer"])
st["bot_total"] += d(bot, st["last_bot"])
st["old_total"] += max(0, old - st["last_old"])
st["last_installer"], st["last_bot"], st["last_old"] = inst, bot, old
st["updated"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(st, open("stats.json", "w"), indent=2)
open("stats.json", "a").write("\n")
print(st)
