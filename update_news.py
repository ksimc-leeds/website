"""
Baab-ul-Ilm website - latest 4 Instagram posts for the Latest News section.

Runs automatically on GitHub every day (see .github/workflows/deploy.yml).
The access token is read from the INSTAGRAM_TOKEN secret and is never
written into the website. Output: insta/news.json and insta/post1-4.jpg
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "insta")
COUNT = 4
API = "https://graph.instagram.com"


def get_json(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def main():
    token = os.environ.get("INSTAGRAM_TOKEN", "").strip()
    if not token:
        print("No INSTAGRAM_TOKEN secret set - skipping Instagram (the site keeps its built-in news).")
        return

    # Ask Instagram to extend the token's life (long-lived tokens last 60 days).
    try:
        q = urllib.parse.urlencode({"grant_type": "ig_refresh_token", "access_token": token})
        get_json(f"{API}/refresh_access_token?{q}")
    except Exception as e:
        print("Note: token refresh skipped:", type(e).__name__)

    fields = "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp"
    q = urllib.parse.urlencode({"fields": fields, "limit": COUNT, "access_token": token})
    try:
        data = get_json(f"{API}/me/media?{q}").get("data", [])
    except urllib.error.HTTPError as e:
        sys.exit(f"Instagram refused the request (HTTP {e.code}). The token may be wrong or expired.")

    os.makedirs(OUT, exist_ok=True)
    posts = []
    for i, p in enumerate(data[:COUNT], start=1):
        img_url = p.get("thumbnail_url") if p.get("media_type") == "VIDEO" else p.get("media_url")
        name = f"post{i}.jpg"
        if img_url:
            urllib.request.urlretrieve(img_url, os.path.join(OUT, name))
        lines = [l.strip() for l in (p.get("caption") or "").splitlines() if l.strip()]
        when = datetime.strptime(p["timestamp"][:19], "%Y-%m-%dT%H:%M:%S")
        posts.append({
            "image": name if img_url else "",
            "title": (lines[0] if lines else "New post")[:90],
            "text": " ".join(lines[1:])[:220],
            "date": f"{when.day} {when.strftime('%b %Y')}",
            "type": "Video" if p.get("media_type") == "VIDEO" else "Instagram",
            "link": p.get("permalink", "https://www.instagram.com/baabulilm_leeds/"),
        })

    with open(os.path.join(OUT, "news.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": datetime.utcnow().strftime("%Y-%m-%d %H:%M"), "posts": posts}, f, ensure_ascii=False, indent=1)
    print(f"Saved {len(posts)} Instagram posts.")


if __name__ == "__main__":
    main()
