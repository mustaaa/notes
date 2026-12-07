---
name: bus8
description: Check when bus 8 leaves Wattstraat (Eindhoven) towards Eindhoven Station, using live bravo.info data. Use when the user asks about bus 8, the next bus to the station, or Wattstraat departures.
---

# Bus 8: Wattstraat → Eindhoven Station

Run the script and relay its output (planned/expected times, cancellations):

```
python3 -I .claude/skills/bus8/scripts/bus8.py
```

- Only bus 8 towards Eindhoven Station is reported. Do not report other lines or directions.
- Data comes from `tussenstation.bravo.info` (the API behind bravo.info). The session's network must allow `tussenstation.bravo.info`; the personal environment "Bus lookups (bravo.info)" does. If the request is refused (HTTP 403 from the proxy), tell the user and propose adding that host with update_environment.
- Times are live and can change; say so briefly.
- Stop id is `NL:S:64100810` (Wattstraat, Eindhoven). If the script finds no departures, say so rather than guessing.
