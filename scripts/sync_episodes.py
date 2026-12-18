import json, re, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
url = "https://www.youtube.com/feeds/videos.xml?channel_id=UCc8qBLryAWps45AUQuF0A5A"
req = urllib.request.Request(url, headers={"User-Agent":"OTMR episode archive"})
with urllib.request.urlopen(req, timeout=30) as response:
    root = ET.fromstring(response.read())
ns = {"a":"http://www.w3.org/2005/Atom","yt":"http://www.youtube.com/xml/schemas/2015"}
path = Path("episodes.json")
episodes = {e["day"]:e for e in json.loads(path.read_text())}
for entry in root.findall("a:entry", ns):
    title = entry.findtext("a:title", "", ns)
    vid = entry.findtext("yt:videoId", "", ns)
    match = re.search(r"\bDAY\s*:?\s*(\d+)\b", title, re.I)
    if match and re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
        day = int(match.group(1))
        if day >= 9:
            episodes[day] = {"day":day,"id":vid,"title":title}
path.write_text(json.dumps(sorted(episodes.values(),key=lambda e:e["day"]),ensure_ascii=False,indent=2)+"\n")
