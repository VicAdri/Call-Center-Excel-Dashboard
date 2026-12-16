# Call Center Performance, October 2020: Findings Report

**Prepared by:** Victor Adrian · **Tools:** Excel (pivot tables, dashboard), Python (pandas) · **Data:** synthetic call-centre dataset, 32,941 contacts

## 1. Executive summary

Billing is the reason for 71% of all contacts, and more than half of contacts (51.9%) end with negative sentiment. Service levels are steady but not strong: 62.6% of contacts are handled within SLA and 12.7% miss it, with almost no difference between the four centres. Los Angeles carries 42% of volume. The fastest gains are likely to come from reducing billing contacts and moving routine billing questions to self-service.

## 2. Scope and method

- Period: 1–30 October 2020 (the source has one extra record dated 31 October, kept in totals).
- Excel pivot tables and dashboard answer five business questions; `scripts/analysis.py` recomputes each figure in pandas and writes `reports/metrics.json`.

## 3. Findings

### 3.1 Volume and handling

| Metric | Value |
|---|---:|
| Contacts | 32,941 |
| Average duration | 25.02 min (range 5–45) |
| Within SLA / below SLA / above SLA | 62.6% / 24.7% / 12.7% |
| CSAT responses | 12,271 (37.3% of contacts) |
| Average CSAT (1–10) | 5.55 |
| Daily volume (1–30 Oct) | 1,045 to 1,170 |

### 3.2 Sentiment

| Sentiment | Contacts | Share |
|---|---:|---:|
| Very Negative | 6,026 | 18.3% |
| Negative | 11,063 | 33.6% |
| Neutral | 8,754 | 26.6% |
| Positive | 3,928 | 11.9% |
| Very Positive | 3,170 | 9.6% |

The negative share is almost identical by reason (51.4%–52.4%) and by SLA outcome (51.8%–52.1%). CSAT is also flat across SLA outcomes (5.53–5.62).

### 3.3 Reasons, channels, locations

- **Reason:** Billing Question 23,462 (71.2%), Payments 4,749 (14.4%), Service Outage 4,730 (14.4%).
- **Channel:** Call-Center 10,639, Chatbot 8,256, Email 7,470, Web 6,576.
- **Call centre:** Los Angeles/CA 13,734, Baltimore/MD 11,012, Chicago/IL 5,419, Denver/CO 2,776. Within-SLA rate 62.0%–63.1% at every centre.
- **State:** California 3,631, Texas 3,572, Florida 2,834, New York 1,786, Virginia 1,164 … Wyoming 11.

## 4. Recommendations

| # | Action | Why | Measure of success |
|---|---|---|---|
| 1 | Simplify bills and send proactive billing notices | 71% of contacts are billing questions | Billing contacts per 1,000 customers |
| 2 | Extend chatbot and web help for top billing intents | Digital already handles 68% of contacts | Containment rate for billing intents |
| 3 | Shorten the CSAT survey and prompt after every channel | Only 37% of contacts rate the service | CSAT response rate above 50% |
| 4 | Review routing so LA overflow reaches Chicago and Denver | LA takes 42% of volume | Above-SLA share at LA |
| 5 | Analyse call notes or transcripts for negative contacts | Sentiment does not vary with reason or SLA here | Identified top three negative drivers |

## 5. Limitations

- The data is synthetic, which is the most likely reason sentiment and CSAT show no link to SLA or reason. In real data these relationships would be the first thing to test.
- One month only; no trend or seasonality.
- CSAT is missing for 63% of contacts, so the average may not represent all customers.
- One correction to the original findings: Denver/CO handled 2,776 calls (previously reported as 2,774).
