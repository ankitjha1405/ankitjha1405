# Writes assets/contrib-30d.svg: public contributions in the last 30 days. Needs GITHUB_TOKEN.
import json, os, urllib.request
from datetime import datetime, timedelta, timezone
now = datetime.now(timezone.utc)
q = {"query": "query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){contributionCalendar{totalContributions}}}}",
     "variables": {"u": "ankitjha1405", "f": (now - timedelta(days=30)).isoformat(), "t": now.isoformat()}}
req = urllib.request.Request("https://api.github.com/graphql", json.dumps(q).encode(),
                             {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"})
n = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
assert isinstance(n, int)
label, val = "CONTRIBUTIONS · LAST 30 DAYS", str(n)
lw, vw = 232, 16 + 11 * len(val)
open("assets/contrib-30d.svg", "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{lw+vw}" height="28" role="img" aria-label="{label}: {val}">
<rect width="{lw}" height="28" fill="#0d0f0c"/><rect x="{lw}" width="{vw}" height="28" fill="#2ECC71"/>
<g font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11" font-weight="700" letter-spacing="1" text-anchor="middle">
<text x="{lw/2}" y="18" fill="#fff">{label}</text><text x="{lw+vw/2}" y="18" fill="#0d0f0c">{val}</text></g></svg>''')
print(n)
