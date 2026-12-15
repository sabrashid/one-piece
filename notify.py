"""Checks the Apex-11 cubari gist for a new One Piece chapter and posts it to Discord."""
import json, os, time, urllib.request
from pathlib import Path

WEBHOOK = os.environ["DISCORD_WEBHOOK"]
PING_ROLE_ID = os.environ.get("PING_ROLE_ID", "").strip()
GIST_RAW = "https://gist.githubusercontent.com/Apex-11/899dfe4ea3f387b8015ca70cfce51c44/raw/onepiece.json"
CUBARI = "https://cubari.moe/read/gist/Z2lzdC9BcGV4LTExLzg5OWRmZTRlYTNmMzg3YjgwMTVjYTcwY2ZjZTUxYzQ0L3Jhdy9vbmVwaWVjZS5qc29u"
STATE = Path("last_chapter.txt")
UA = {"User-Agent": "tcb-notifier (github actions)"}


def fmt(n):
    return str(int(n)) if float(n).is_integer() else str(n)


def get_chapters():
    req = urllib.request.Request(f"{GIST_RAW}?t={int(time.time())}", headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["chapters"]


def post(n, info):
    url = f"{CUBARI}/{fmt(n).replace('.', '-')}/1/"
    embed = {
        "title": f"One Piece {fmt(n)} is out!",
        "description": f"**{info.get('title') or 'Chapter ' + fmt(n)}**\n[Read it on Cubari]({url})",
        "url": url,
        "color": 0xE74C3C,
        "footer": {"text": "TCB Scans"},
    }
    pages = info.get("groups", {}).get("TCB")
    if isinstance(pages, list) and pages:
        embed["image"] = {"url": pages[0]}
    body = {"embeds": [embed], "allowed_mentions": {"roles": [PING_ROLE_ID] if PING_ROLE_ID else []}}
    if PING_ROLE_ID:
        body["content"] = f"<@&{PING_ROLE_ID}>"
    req = urllib.request.Request(WEBHOOK, data=json.dumps(body).encode(),
                                 headers={**UA, "Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30)


def main():
    chapters = {float(k): v for k, v in get_chapters().items()}
    last = float(STATE.read_text().strip()) if STATE.exists() else max(chapters)
    new = sorted(n for n in chapters if n > last)
    if not new:
        print(f"nothing new (latest {fmt(max(chapters))})")
        return
    for n in new:
        post(n, chapters[n])
        STATE.write_text(fmt(n) + "\n")
        print(f"posted {fmt(n)}")


if __name__ == "__main__":
    main()
