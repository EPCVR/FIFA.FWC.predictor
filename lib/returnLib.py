import json
import urllib
import mainLib as mL

def get_team(text):
    text = mL.norm(text)

    if text in list.teams:
        return text

    for code, data in list.teams.items():
        if text == data[0].upper():
            return code

    return None

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=8) as r:
        return json.loads(r.read().decode("utf-8"))

def fetch_live_matches():
    try:
        data = fetch_json(mL.ESPN_URL)
        matches = []

        for event in data.get("events", []):
            comp = event["competitions"][0]
            competitors = comp["competitors"]

            if len(competitors) != 2:
                continue

            t1, t2 = competitors[0], competitors[1]

            matches.append({
                "code1": mL.norm(t1["team"].get("abbreviation", "")),
                "code2": mL.norm(t2["team"].get("abbreviation", "")),
                "name1": t1["team"].get("displayName", ""),
                "name2": t2["team"].get("displayName", ""),
                "score1": int(t1.get("score", 0)),
                "score2": int(t2.get("score", 0)),
                "status": event["status"]["type"].get("description", "Unknown"),
                "state": event["status"]["type"].get("state", "unknown")
            })

        return matches

    except Exception as e:
        print("Live data failed:", e)
        return []

