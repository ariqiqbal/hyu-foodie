"""HYU Foodie - read the Kakao Map review score for each place in places.json.

Run on your own computer, in the hyu-foodie-web folder:
    python fetch_kakao_ratings.py
It writes kakao_ratings.json. Upload that file to GitHub.

Note: this uses the same data the Kakao Map place page shows. It is not an
official Kakao API and can stop working if Kakao changes the page. Check
Kakao's terms of use. The script waits 1 second between places.
"""
import json, time, datetime, urllib.request

places = json.load(open("places.json", encoding="utf-8"))
out = {}
for i, p in enumerate(places, 1):
    k = p.get("k")
    if not k:
        continue
    req = urllib.request.Request(
        f"https://place.map.kakao.com/places/panel3/{k}",
        headers={"pf": "web", "User-Agent": "Mozilla/5.0", "Referer": f"https://place.map.kakao.com/{k}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            j = json.load(r)
        s = (j.get("kakaomap_review") or {}).get("score_set") or {}
        avg, cnt = float(s.get("average_score") or 0), int(s.get("review_count") or 0)
        out[k] = [round(avg, 2), cnt]
        print(f"{i:3}/{len(places)} {p['name'][:30]:30} {avg:.1f} ({cnt})")
    except Exception as e:
        print(f"{i:3}/{len(places)} {p['name'][:30]:30} ERROR {e}")
    time.sleep(1)

json.dump({"updated": "Kakao " + datetime.date.today().isoformat(), "r": out},
          open("kakao_ratings.json", "w", encoding="utf-8"), ensure_ascii=False)
print("Done. Wrote kakao_ratings.json with", len(out), "places.")
