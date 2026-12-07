#!/usr/bin/env python3
"""Next bus 8 departures from Wattstraat (Eindhoven) to Eindhoven Station."""
import base64, json, urllib.parse, urllib.request
from datetime import datetime

API = "https://tussenstation.bravo.info/imp_api.php"
STOP = "NL:S:64100810"  # Wattstraat, Eindhoven
LINE, DEST = "8", "Eindhoven Station"

payload = base64.b64encode(json.dumps({"stopplace_id": STOP}).encode()).decode()
url = API + "?" + urllib.parse.urlencode({"type": "stop_departures", "payload": payload})
req = urllib.request.Request(url, headers={"Accept": "application/json"})
data = json.load(urllib.request.urlopen(req, timeout=30))

rows = [d for d in data["data"]["departures"]
        if d["line"]["publicCode"] == LINE and d["destination"] == DEST]
hm = lambda s: datetime.fromisoformat(s).strftime("%H:%M")
if not rows:
    print("No bus 8 departures to Eindhoven Station found.")
for d in rows:
    p, e = hm(d["aimedDepartureTime"]), hm(d["expectedDepartureTime"])
    if d["cancelled"]:
        print(f"{p}  CANCELLED")
    else:
        print(f"{p}  expected {e}" + ("" if p == e else "  (delayed)"))
