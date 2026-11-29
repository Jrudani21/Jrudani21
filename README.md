<!--
  Direction: quiet instrument (newsprint and brass).
  Type is Stack Sans, converted to outlines because GitHub strips @font-face.
  Every plate is generated from real data: python assets/make_assets.py
  Stack Sans is licensed under the SIL Open Font License.
-->
# Janak Rudani

<img src="assets/hero.svg" alt="Data analyst in Winnipeg. I answer practical questions with statistics and build AI tools whose behaviour can be inspected. Open to data analyst and AI-tooling roles. A grid counts 5,790 model-usage records from 13 August to 29 November 2026 by weekday and hour, UTC-6; brass cells hold 300 or more." />

The grid is drawn from a usage ledger. Each record holds the model tier, model, token counts and estimated cost. Most records come from Ken, my desktop assistant; the rest come from the agents' shared client. A job rebuilds the public dashboard from them every night.

## Work

<img src="assets/work.svg" alt="Selected work. Sure?: explains a risky Claude Code command in plain language before you approve it; Python, MIT licence. escalation-bench: tests when a free model should ask a critic for help, five tasks scored against hidden tests; Python. nl-playwright-gen: writes and runs a Playwright test from a plain-English requirement and rejects a repair that weakens the assertion; TypeScript. delivery-gate: checks a data delivery against the order that was paid for; Python." />

**[Sure?](https://github.com/Jrudani21/sure)** · **[escalation-bench](https://github.com/Jrudani21/escalation-bench)** ([case study](https://jrudani21.github.io/case-study-escalation.html)) · **[nl-playwright-gen](https://github.com/Jrudani21/nl-playwright-gen)** · **[delivery-gate](https://github.com/Jrudani21/delivery-gate)**

## The fleet

<img src="assets/fleet.svg" alt="One request, end to end. An agent calls chat() on the shared client and names a tier, or a task kind picks one. The client looks in the cache: an exact match first, then a semantic match for short prompts; a hit returns the reply with no model call. On a miss it tries the requested tier, then cheaper tiers, with local last. A tier is skipped while its circuit breaker is open, and the paid DeepSeek tiers are skipped after one dollar of spend that day; an error or empty reply moves on to the next tier; if every tier fails, the call raises an error. Free-tier replies go through rule checks, and a failed check is logged. Off the request path, each model reply from a non-Claude tier appends a usage record with tier, model, tokens and estimated cost; only the day's total spend feeds back, as the one-dollar skip. Cache hits, failures and Claude calls leave no record. The dashboard is rebuilt from those records every night at 05:00. Readout: 22 agents in the repo, 34 bots of which 13 run on a timer, 8 model tiers in the fallback chains." />

[**jurassic-park**](https://github.com/Jrudani21/jurassic-park) holds the 22 agents and the shared client they call. The 34 bots are defined separately, in my assistant's bot config. The tier order for each starting tier is in [the client's fallback table](https://github.com/Jrudani21/jurassic-park/blob/main/agents/_shared/llm.py#L160-L173), and the [dashboard](https://jrudani21.github.io/jurassic-park/) shows the bots, their runs and the budget ledger.

<details>
<summary><strong>What the agents and bots do, and why</strong></summary>

**Agents** are scripts in jurassic-park. Each does one job and calls the shared client, so caching, fallback, breakers and the usage ledger apply to every agent without per-agent code. Nine are built on LangChain, LangGraph, CrewAI or LlamaIndex and the other 13 are plain Python, so the client runs under each of those setups.

| Group | Agents | What they do |
|---|---|---|
| Research and reading | 01 web research, 03 PDF Q&A, 06 news summarizer, 19 competitive analysis, 22 vault RAG | Search or read sources and return a report, or an answer with the files it came from. |
| Code | 02 code review, 07 GitHub issue triage, 15 unit-test generator, 16 documentation writer | Review code for bugs and security issues, label issues, draft pytest suites and docstrings. |
| Data | 04 SQL query, 08 data analysis, 11 stock research | Answer questions over a SQLite database, a CSV or Excel file, or Yahoo Finance data. |
| Writing | 05 email drafting, 09 resume parser, 10 meeting notes, 14 social media, 18 job application | Turn notes, transcripts or a CV into structured JSON or a draft. |
| Other examples | 12 travel planner, 13 customer support, 17 recipes, 20 debate | Plan a trip with three CrewAI roles, answer support questions from a knowledge base and route escalations, suggest recipes, and run a two-sided debate with a judge. |
| Privacy | 21 PII sanitization | Removes personal data from text before it reaches a model. Its local mode is plain regex, with no network call. |

**Bots** are entries in my assistant's bot config. Each names what to run, which model tier to use, a daily run cap and a cost budget. They sit in four fleets (ops, QA, research and career). 13 run on a timer (hourly, daily or weekly), three of them standbys that run only if the primary misses its window; the other 21 run when asked.

| Kind | Bots | What they do |
|---|---|---|
| Agent runners | 20 | Each runs one agent above with a fixed tier: local for extraction (CV parsing, meeting notes, the daily news digest), DeepSeek pro for financial and data analysis and for debate, flash for most others. |
| Fleet leads | 4 | One per fleet, three of them daily. Checks every bot ran when its schedule says, flags stale or over-budget bots and writes a fleet report. The check is rule-based. |
| Provider health | 2 | Pings every model provider daily and alerts only when a status changes. No model call. |
| QA testers | 2 | Hourly Playwright probes against a local sandbox, silent unless a new bug appears. No model call. |
| Research jobs | 6 | Deep research on demand, three jobs for a personal weather-market project, and daily research that feeds my job search (a primary and a standby). |

**Why it is built this way.** The tier is chosen per job, so a parsing task never reaches a paid model, and five bots use no model at all. The run caps and budgets give the fleet leads something concrete to check, so a bot that stops running or overspends shows up in the next daily report.

</details>

## Data work

- **[Medicare cross-country billing](https://github.com/Jrudani21/medicare-fraud-detector)** flags providers who bill from a U.S. address and a foreign country in overlapping date windows, using an SQL self-join, then scores each flag. It runs on 9,936 synthetic claims in the CMS schema, in a [Streamlit app](https://medicare-fraud-detector.streamlit.app/).
- **[COVID-19 dashboard](https://github.com/Jrudani21/covid-dashboard)** maps cases per million by country with Plotly, from the public disease.sh API. Its historical feed ends in March 2023.
- **[QLoRA fine-tuning](https://github.com/Jrudani21/llm-finetune)** fine-tunes Qwen2.5-7B-Instruct in 4-bit on an 8 GB RTX 4060, from a 240-pair statistics dataset that a review script checks first, then exports the model to Ollama as GGUF.

<img src="assets/medicare-app.png" alt="The Medicare billing detector running on synthetic data: 2,000 providers, 200 flagged, 136 high risk, 854,792 dollars at risk, with bar charts of flagged providers by foreign country and average charge inflation by country" />

*Synthetic claims, so the counts and the dollar figure describe the generated data, not real providers. A flag is a lead for review, not proof of fraud.*

The statistical foundations are still here, because an analyst should be able to show them: [linear models and ANOVA](https://github.com/Jrudani21/palmer-penguins-linear-models), [logistic regression with ROC/AUC](https://github.com/Jrudani21/telco-churn-logistic-regression), [Poisson and negative binomial count models](https://github.com/Jrudani21/bike-share-demand-count-regression), [ARIMA forecasting](https://github.com/Jrudani21/air-passengers-timeseries).

## Elsewhere

[LinkedIn](https://www.linkedin.com/in/janakrudani21) · [Portfolio](https://jrudani21.github.io)
