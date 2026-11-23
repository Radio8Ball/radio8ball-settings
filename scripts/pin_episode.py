"""Writes pinned.json for the Radio8Ball app from the podcast feed.
Usage: python3 scripts/pin_episode.py <episode number | newest>"""
import json, re, sys, html, urllib.request

FEED = ("https://www.omnycontent.com/d/playlist/4b0e10e0-9179-4aa8-8f70-aa5e001ce4b8/"
        "85362cea-01e6-41cf-85f6-aa6300080ced/2560c573-ea41-4bfb-84db-aa6300080d0e/podcast.rss")

choice = (sys.argv[1] if len(sys.argv) > 1 else "newest").strip().lower().lstrip("#")
xml = urllib.request.urlopen(urllib.request.Request(FEED, headers={"User-Agent": "radio8ball-settings"}), timeout=60).read().decode("utf-8")
channel_image = (re.search(r'<itunes:image href="([^"]+)"', xml.split("<item>")[0]) or [None, None])[1]

episodes = []
for item in re.findall(r"<item>(.*?)</item>", xml, re.S):
    def tag(pattern):
        m = re.search(pattern, item, re.S)
        return m.group(1).strip() if m else None
    title = tag(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>")
    audio = tag(r'<enclosure[^>]*url="([^"]+)"')
    number = tag(r"<itunes:episode>(\d+)</itunes:episode>")
    if title and audio:
        episodes.append({
            "episode": int(number) if number else None,
            "title": html.unescape(title),
            "audio_url": html.unescape(audio),
            "image_url": html.unescape(tag(r'<itunes:image href="([^"]+)"') or channel_image or ""),
            "published": tag(r"<pubDate>(.*?)</pubDate>"),
        })

if choice == "newest":
    chosen = episodes[0]
else:
    matches = [e for e in episodes if str(e["episode"]) == choice]
    if not matches:
        sys.exit(f"Episode {choice} not found. The feed has episodes "
                 f"{min(e['episode'] for e in episodes if e['episode'])} to {max(e['episode'] for e in episodes if e['episode'])}.")
    chosen = matches[0]

with open("pinned.json", "w") as f:
    json.dump(chosen, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"Pinned episode {chosen['episode']}: {chosen['title']}")
