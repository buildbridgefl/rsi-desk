"""
Auto-trendline study (SIMULATED, SPY/QQQ shares, no options).

Question: do trendlines the computer draws itself work as levels, and does
adding price action + volume (the level-alert checks) make them better?

Trendlines: swing lows / highs on HOURLY bars. A swing low is a bar whose low
is the lowest of the K bars on each side; it is only KNOWN K bars later (no
lookahead). Support line = the last two known swing lows with the 2nd higher
than the 1st (a rising line). Resistance = the last two known swing highs with
the 2nd lower than the 1st (a falling line). The line is extended forward bar
by bar and dropped once it is older than MAX_AGE bars from its 2nd point.

Signals, on a closed hourly bar (first per side per day):
  TOUCH      : bar low touches support (or close within 0.3% above it) -> LONG.
               Bar high touches resistance (or close within 0.3% below) -> SHORT.
  TOUCH+PA+V : the same touch AND the level-alert checks: sellers pressing
               ((close-open)/(high-low) <= -0.40) into support / buyers pressing
               (>= +0.40) into resistance, AND volume z > 1.0 vs the same hour
               on the prior 20 sessions.
Entry next bar's open. Exits: same day's close, and next day's close. 2 bps/side.
Benchmark: entering at EVERY bar's open, same side, same exit.
p = share of 5000 random benchmark samples (same size) with an average as good.

Usage: python study_trendlines.py      -> trendline_results.md, trendline_trades.csv
"""
import csv, math, random, sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
TICKERS = ["SPY", "QQQ"]
KS = [3, 5]                 # swing strength (bars each side)
MAX_AGE = 70                # bars (~10 sessions) after the 2nd point
NEAR = 0.003
PRESS = 0.40
ZMIN = 1.0
TOD = 20
COST = 2 / 1e4
TEST_MONTHS = 6


def fetch(tk):
    import yfinance as yf
    h = yf.Ticker(tk).history(period="730d", interval="1h", prepost=False, auto_adjust=False)
    if h.empty:
        raise RuntimeError(f"{tk}: no bars")
    out = []
    for ts, r in h.iterrows():
        t = ts.tz_convert(ET)
        hm = t.hour * 60 + t.minute
        if hm < 570 or hm >= 960:
            continue
        out.append({"t": t, "d": t.date().isoformat(), "o": float(r.Open), "h": float(r.High),
                    "l": float(r.Low), "c": float(r.Close), "v": float(r.Volume)})
    return out


def slot(t):
    return min(6, max(0, (t.hour * 60 + t.minute - 570) // 60))


def run_ticker(bars):
    n = len(bars)
    for b in bars:
        b["slot"] = slot(b["t"])
    days = sorted({b["d"] for b in bars})
    di = {d: i for i, d in enumerate(days)}
    last_close = {}
    for b in bars:
        last_close[b["d"]] = b["c"]
    # volume z vs same slot, prior TOD sessions
    hist = {}
    for b in bars:
        hist.setdefault(b["slot"], []).append((b["d"], b["v"]))
    for b in bars:
        prev = [v for d, v in hist[b["slot"]] if d < b["d"]][-TOD:]
        if len(prev) >= 10:
            m = sum(prev) / len(prev)
            sd = math.sqrt(sum((x - m) ** 2 for x in prev) / (len(prev) - 1))
            b["z"] = (b["v"] - m) / sd if sd > 0 else 0.0
        else:
            b["z"] = None

    def exits(i_entry, side):
        e = bars[i_entry]
        S = e["o"]; sg = 1 if side == "long" else -1
        r = {}
        r["day"] = sg * (last_close[e["d"]] - S) / S - 2 * COST
        k = di[e["d"]] + 1
        r["next"] = sg * (last_close[days[k]] - S) / S - 2 * COST if k < len(days) else None
        return r

    # benchmark: every bar open (bars after the first of each day), both sides
    bench = {"long": [], "short": []}
    for i in range(1, n):
        if bars[i]["d"] != bars[i - 1]["d"]:
            continue
        for side in bench:
            x = exits(i, side); x["d"] = bars[i]["d"]
            bench[side].append(x)

    results = {}
    for K in KS:
        lows, highs = [], []          # known pivots: (index, price)
        fired = {}
        trades = {"TOUCH": [], "TOUCH+PA+V": []}
        for i in range(n):
            j = i - K                  # pivot candidate becomes known at bar i
            if j - K >= 0:
                win = bars[j - K:j + K + 1]
                if bars[j]["l"] == min(x["l"] for x in win):
                    lows.append((j, bars[j]["l"]))
                if bars[j]["h"] == max(x["h"] for x in win):
                    highs.append((j, bars[j]["h"]))
            b = bars[i]
            if i + 1 >= n or bars[i + 1]["d"] != b["d"]:
                continue               # need an entry bar on the same day
            lines = []
            if len(lows) >= 2 and lows[-1][1] > lows[-2][1] and i - lows[-1][0] <= MAX_AGE:
                (i1, y1), (i2, y2) = lows[-2], lows[-1]
                lines.append(("long", y1 + (y2 - y1) * (i - i1) / (i2 - i1)))
            if len(highs) >= 2 and highs[-1][1] < highs[-2][1] and i - highs[-1][0] <= MAX_AGE:
                (i1, y1), (i2, y2) = highs[-2], highs[-1]
                lines.append(("short", y1 + (y2 - y1) * (i - i1) / (i2 - i1)))
            rng = b["h"] - b["l"]
            press = (b["c"] - b["o"]) / rng if rng > 0 else 0.0
            for side, L in lines:
                if side == "long":
                    touch = L <= b["c"] and (b["l"] <= L or (b["c"] - L) / b["c"] <= NEAR)
                    pa = press <= -PRESS
                else:
                    touch = L >= b["c"] and (b["h"] >= L or (L - b["c"]) / b["c"] <= NEAR)
                    pa = press >= PRESS
                if not touch:
                    continue
                for rule, ok in (("TOUCH", True), ("TOUCH+PA+V", pa and b["z"] is not None and b["z"] > ZMIN)):
                    key = (rule, side, b["d"])
                    if ok and key not in fired:
                        fired[key] = True
                        x = exits(i + 1, side)
                        x.update({"d": b["d"], "time": bars[i + 1]["t"].strftime("%H:%M"), "side": side,
                                  "line": round(L, 2), "close": round(b["c"], 2), "press": round(press, 2),
                                  "z": None if b["z"] is None else round(b["z"], 2), "K": K, "rule": rule})
                        trades[rule].append(x)
        results[K] = trades
    return results, bench


def stats(rows, bench, ex, rng):
    r = [t[ex] for t in rows if t[ex] is not None]
    b = [t[ex] for t in bench if t[ex] is not None]
    if not r:
        return None
    avg = sum(r) / len(r)
    p = None
    if len(b) >= len(r):
        p = sum(1 for _ in range(5000) if sum(rng.sample(b, len(r))) / len(r) >= avg) / 5000
    return {"n": len(r), "win": sum(1 for x in r if x > 0) / len(r) * 100, "avg": avg * 100,
            "bavg": sum(b) / len(b) * 100 if b else float("nan"), "p": p}


def main():
    rng = random.Random(11)
    now = datetime.now(ET)
    test_start = (now - timedelta(days=round(TEST_MONTHS * 30.4))).date().isoformat()
    L = ["# Auto-trendline study (shares, simulated)", "",
         f"Run {now:%Y-%m-%d %H:%M} ET. TEST = {test_start} to today; CHECK = everything before.",
         "Avg = average % per trade after 2 bps/side. Edge = Avg minus benchmark (every bar, same side, same exit).", ""]
    allrows = []
    for tk in TICKERS:
        bars = fetch(tk)
        res, bench = run_ticker(bars)
        L += [f"## {tk}  ({bars[0]['d']} to {bars[-1]['d']})", "",
              "| Swing K | Rule | Side | Window | Exit | Trades | Win % | Avg % | Benchmark % | Edge % | p |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for K, tr in res.items():
            for rule, rows in tr.items():
                for t in rows:
                    allrows.append({"ticker": tk, **t})
                for side in ("long", "short"):
                    for wname, cond in (("TEST", lambda d: d >= test_start), ("CHECK", lambda d: d < test_start)):
                        rr = [t for t in rows if t["side"] == side and cond(t["d"])]
                        bb = [t for t in bench[side] if cond(t["d"])]
                        for ex in ("day", "next"):
                            s = stats(rr, bb, ex, rng)
                            if not s:
                                L.append(f"| {K} | {rule} | {side} | {wname} | {ex} | 0 | | | | | |")
                                continue
                            pv = "" if s["p"] is None else f"{s['p']:.3f}"
                            L.append(f"| {K} | {rule} | {side} | {wname} | {ex} | {s['n']} | {s['win']:.0f} | "
                                     f"{s['avg']:+.3f} | {s['bavg']:+.3f} | {s['avg'] - s['bavg']:+.3f} | {pv} |")
        L.append("")
    L += ["## How to read this", "",
          "- Compare TOUCH with TOUCH+PA+V on the same line: that is the test of whether price action + volume help.",
          "- Under 30 trades means nothing. A good TEST with a bad CHECK is luck.",
          "- 64 cells tested; ~3 will hit p < 0.05 by chance.",
          "- Shares only. Options would add spread and decay on top."]
    open("trendline_results.md", "w").write("\n".join(L) + "\n")
    if allrows:
        keys = sorted({k for r in allrows for k in r})
        with open("trendline_trades.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(allrows)
    print("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
