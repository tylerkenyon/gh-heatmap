#!/usr/bin/env python3
import re, sys, urllib.request
from datetime import date, timedelta, datetime

# github contribution heatmap in the terminal, no token needed
# it just parses the profile page, levels 0-4 like the website

L = "  ░▒▓█"  # nothing ... lots

def grab(u):
    for url in ("https://github.com/users/%s/contributions" % u,
                "https://github.com/%s" % u):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            return urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
        except Exception:
            continue
    return ""

def main():
    # block chars dont fit in cp1252, force utf8 out (replace so we never crash)
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    u = sys.argv[1] if len(sys.argv) > 1 else input("github user: ")
    html = grab(u.strip())
    # github puts an id attr between date and level now, so match loosely
    days = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*?data-level="(\d)"', html)
    if not days:
        print("couldnt find contribution data for", u)
        return

    # group into weeks, monday first so it lines up like github
    w = {}
    for d, l in days:
        dt = datetime.strptime(d, "%Y-%m-%d")
        k = dt.isocalendar()[:2]
        w.setdefault(k, [0] * 7)[dt.weekday()] = int(l)

    print(u)
    print("".join(L[i] for i in range(5)), "  less -> more")
    print("")
    weeks = sorted(w.items())
    for i in range(7):
        print("".join(L[c[i]] for _, c in weeks))

    # streak stuff from the day level data
    m = {d: int(l) for d, l in days}
    longest = run = 0
    for d, l in sorted(days):
        if int(l) > 0:
            run += 1
            longest = max(longest, run)
        else:
            run = 0
    cur = 0
    d = date.today()
    while m.get(d.strftime("%Y-%m-%d"), 0) > 0:
        cur += 1
        d -= timedelta(days=1)

    print("")
    print("current streak: %d days" % cur)
    print("longest streak: %d days" % longest)
    print("total: %d" % sum(1 for l in m.values() if l > 0))

if __name__ == "__main__":
    main()
