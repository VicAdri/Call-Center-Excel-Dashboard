# 📞 Call Center Performance Dashboard (October 2020)

**Microsoft Excel · Pivot tables · Python (reproducible checks)**

A one-month review of 32,941 customer contacts across four US call centres: why customers get in touch, how they feel afterwards, and whether the team responds within its service-level agreement (SLA). The Excel workbook holds the data, pivot tables and an interactive dashboard; a Python script recomputes every figure here from the same data.

📊 [Excel workbook and dashboard](workbook/call_center_dashboard.xlsx) · 📝 [Full findings report](reports/findings.md)

---

## Business questions

1. How does customer sentiment vary across calls?
2. Which call centre handles the most calls?
3. Which states generate the most calls?
4. What is the most common reason for calling?
5. What is the average call duration, and how often is the SLA met?

## Headline numbers

| Contacts | Avg duration | Within SLA | Negative sentiment | Avg CSAT (1–10) | CSAT response rate |
|---:|---:|---:|---:|---:|---:|
| **32,941** | **25.0 min** | **62.6%** | **51.9%** | **5.55** | **37.3%** |

## Key insights

**1. More than half of all calls end negative.** Negative (11,063) and Very Negative (6,026) together make up 51.9% of calls; only 21.5% are Positive or Very Positive.

![Sentiment](images/sentiment.png)

**2. Billing questions are 71% of demand.** Billing Question drives 23,462 calls, about five times as many as Payments (4,749) or Service Outage (4,730).

![Reasons](images/reasons.png)

**3. Los Angeles carries the heaviest load.** Los Angeles/CA handled 13,734 calls (42%), Baltimore/MD 11,012, Chicago/IL 5,419 and Denver/CO 2,776. California (3,631), Texas (3,572) and Florida (2,834) are the top calling states; Wyoming has the fewest (11).

![Call centres](images/call_centers.png)

**4. About one in eight contacts misses the SLA.** 12.7% of contacts were answered above the SLA time, 62.6% within it and 24.7% faster than required. The rate is nearly identical at every centre (62.0%–63.1% within SLA).

![SLA](images/sla.png)

**5. Digital channels already handle most contacts.** Phone (Call-Center) is the single largest channel at 32%, but Chatbot, Email and Web together handle 68%.

![Channels](images/channels.png)

## Recommendations

- **Attack billing demand at the source.** With 71% of contacts about billing, clearer bills, a billing FAQ and proactive notices would cut the biggest call driver.
- **Route billing to self-service.** Train the chatbot and web help on the top billing intents, so agents focus on outages and complex cases.
- **Raise CSAT coverage.** Only 37% of contacts left a CSAT score; a shorter survey or post-chat prompt would give a reliable satisfaction measure.
- **Balance staffing toward Los Angeles.** It handles 42% of volume; check whether overflow routing to Chicago and Denver can share the load.
- **Dig into the drivers of negative sentiment.** In this dataset sentiment barely changes with reason or SLA outcome (about 52% negative in every group), so agent notes or call transcripts are needed to find the real cause.

## Data

Synthetic call-centre dataset (*Real World Fake Data*, 2020), 32,941 rows × 13 columns: `id`, `customer_name`, `sentiment`, `csat_score`, `call_timestamp`, `call_day`, `reason`, `city`, `state`, `channel`, `response_time`, `call duration in minutes`, `call_center`. Names are fictitious. The data covers 1–30 October 2020 plus a single record on 31 October.

## Approach

1. **Load** the raw data into the `Call Center Data` sheet as the single source for every pivot.
2. **Summarise** with pivot tables for sentiment, reason, channel, call centre, SLA, day and state (exported in [`data/processed/pivot_summary.csv`](data/processed/pivot_summary.csv)).
3. **Dashboard** sheet with slicers and charts answering the five questions.
4. **Verify** with [`scripts/analysis.py`](scripts/analysis.py), which recomputes the figures and saves [`reports/metrics.json`](reports/metrics.json) and the charts above.

## Repository structure

```
├── workbook/            Excel workbook: data, pivots, dashboard, questions & findings
├── data/
│   ├── raw/             Data sheet exported to CSV
│   └── processed/       Pivot summary export
├── images/              Charts used in this README
├── reports/             Findings report and metrics.json
├── scripts/             analysis.py + vizstyle.py
└── requirements.txt
```

## Reproduce

```bash
pip install -r requirements.txt
python scripts/analysis.py
```

---

**Victor Adrian**, Data Analyst · [GitHub](https://github.com/VicAdri)
