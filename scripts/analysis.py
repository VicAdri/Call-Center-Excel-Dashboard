"""Recompute every README figure and chart from the call-centre data.

Run from the repo root:  python scripts/analysis.py
Step 1 exports the data sheet of the Excel workbook to data/raw (once).
"""
import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

import vizstyle as vs

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "call_center_oct2020.csv"
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)

if not RAW.exists():
    df = pd.read_excel(ROOT / "workbook" / "call_center_dashboard.xlsx",
                       sheet_name="Call Center Data")
    df.to_csv(RAW, index=False)
df = pd.read_csv(RAW, parse_dates=["call_timestamp"])
df = df.rename(columns={"call duration in minutes": "duration_min"})

n = len(df)
pct = lambda s: (s / s.sum() * 100).round(1)
m = {
    "calls": n,
    "period": f"{df.call_timestamp.min():%Y-%m-%d} to {df.call_timestamp.max():%Y-%m-%d}",
    "avg_duration_min": round(df.duration_min.mean(), 2),
    "csat_responses": int(df.csat_score.notna().sum()),
    "csat_response_rate_pct": round(df.csat_score.notna().mean() * 100, 1),
    "avg_csat": round(df.csat_score.mean(), 2),
    "sentiment": df.sentiment.value_counts().to_dict(),
    "sentiment_pct": pct(df.sentiment.value_counts()).to_dict(),
    "reason": df.reason.value_counts().to_dict(),
    "reason_pct": pct(df.reason.value_counts()).to_dict(),
    "channel": df.channel.value_counts().to_dict(),
    "sla": df.response_time.value_counts().to_dict(),
    "sla_pct": pct(df.response_time.value_counts()).to_dict(),
    "call_center": df.call_center.value_counts().to_dict(),
    "top_states": df.state.value_counts().head(5).to_dict(),
    "bottom_states": df.state.value_counts().tail(3).to_dict(),
}
neg = df.sentiment.isin(["Negative", "Very Negative"])
pos = df.sentiment.isin(["Positive", "Very Positive"])
m["negative_share_pct"] = round(neg.mean() * 100, 1)
m["positive_share_pct"] = round(pos.mean() * 100, 1)
m["within_sla_by_center_pct"] = (df.assign(w=df.response_time.eq("Within SLA"))
                                 .groupby("call_center").w.mean().mul(100).round(1).to_dict())
m["csat_by_center"] = df.groupby("call_center").csat_score.mean().round(2).to_dict()
m["csat_by_sla"] = df.groupby("response_time").csat_score.mean().round(2).to_dict()
m["negative_share_by_reason_pct"] = (df.assign(n=neg).groupby("reason").n.mean()
                                     .mul(100).round(1).to_dict())
m["negative_share_by_sla_pct"] = (df.assign(n=neg).groupby("response_time").n.mean()
                                  .mul(100).round(1).to_dict())
daily = df[df.call_timestamp.dt.day <= 30].groupby(df.call_timestamp.dt.date).size()
m["busiest_day_oct1_30"] = {str(daily.idxmax()): int(daily.max())}
m["quietest_day_oct1_30"] = {str(daily.idxmin()): int(daily.min())}
m["calls_on_oct31"] = int((df.call_timestamp.dt.day == 31).sum())  # partial day in source
(ROOT / "reports").mkdir(exist_ok=True)
(ROOT / "reports" / "metrics.json").write_text(json.dumps(m, indent=2, default=str))

# ---- charts ----
order = ["Very Negative", "Negative", "Neutral", "Positive", "Very Positive"]
s = df.sentiment.value_counts().reindex(order)
fig, ax = plt.subplots(figsize=(8.5, 4.2))
vs.vbar(ax, order, list(s.values), highlight={"Very Negative", "Negative"},
        title=f"{m['negative_share_pct']:.0f}% of calls end negative",
        sub="Calls by customer sentiment, October 2020", yfmt=vs.thousands)
vs.save(fig, IMG / "sentiment.png")

r = df.reason.value_counts()
fig, ax = plt.subplots(figsize=(8.5, 3.2))
vs.hbar(ax, list(r.index), list(r.values), highlight={r.index[0]},
        fmt=lambda v: f"{v:,.0f}  ({v/n*100:.0f}%)",
        title="Billing questions dominate demand", sub="Calls by reason, October 2020",
        xfmt=vs.thousands)
vs.save(fig, IMG / "reasons.png")

c = df.call_center.value_counts()
fig, ax = plt.subplots(figsize=(8.5, 3.4))
vs.hbar(ax, list(c.index), list(c.values), highlight={c.index[0]},
        title="Los Angeles handles the most calls", sub="Calls by call centre, October 2020",
        xfmt=vs.thousands)
vs.save(fig, IMG / "call_centers.png")

sla_order = ["Below SLA", "Within SLA", "Above SLA"]
sv = df.response_time.value_counts().reindex(sla_order)
fig, ax = plt.subplots(figsize=(8, 3.8))
vs.vbar(ax, sla_order, list(sv.values / n * 100), highlight={"Above SLA"},
        fmt=lambda v: f"{v:.1f}%", title="About 1 in 8 calls miss the SLA",
        sub="Share of calls by response time vs. SLA, October 2020")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
vs.save(fig, IMG / "sla.png")

ch = df.channel.value_counts()
fig, ax = plt.subplots(figsize=(8.5, 3.4))
vs.hbar(ax, list(ch.index), list(ch.values), highlight={ch.index[0]},
        fmt=lambda v: f"{v:,.0f}  ({v/n*100:.0f}%)",
        title="Phone is still the main channel, but digital is 68%",
        sub="Contacts by channel, October 2020", xfmt=vs.thousands)
vs.save(fig, IMG / "channels.png")
print(json.dumps(m, indent=1, default=str))
