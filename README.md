<!--
  Direction: quiet instrument (newsprint and brass).
  Type is Stack Sans, converted to outlines because GitHub strips @font-face.
  Every plate is generated from real data: python assets/make_assets.py
  Stack Sans is licensed under the SIL Open Font License.
-->
# Janak Rudani

<img src="assets/hero.svg" alt="Data analyst in Winnipeg. I build AI agents that run unattended, then keep the books on them. A grid shows every call the fleet logged, 5,790 in 109 days, counted by weekday and hour." />

Every run records its model, tokens, latency and verdict. A dashboard rebuilds those numbers nightly from the usage table, so the fleet can be audited instead of admired.

When a job fails, I hear about it before it costs me anything. That is the whole design constraint.

## Work

<img src="assets/work.svg" alt="Selected work. Sure?: explains a risky command in plain language before you approve it, safety cards for Claude Code, MIT licence. escalation-bench: when a free model needs a critic, five tasks, hidden-test scoring, Python. nl-playwright-gen: a plain-English requirement becomes a real test with no fake passes, TypeScript. delivery-gate: a manifest that reports itself is not evidence, checks a data delivery against the order that was paid for, Python." />

**[Sure?](https://github.com/Jrudani21/sure)** · **[escalation-bench](https://github.com/Jrudani21/escalation-bench)** ([case study](https://jrudani21.github.io/case-study-escalation.html)) · **[nl-playwright-gen](https://github.com/Jrudani21/nl-playwright-gen)** · **[delivery-gate](https://github.com/Jrudani21/delivery-gate)**

## The fleet

<img src="assets/fleet.svg" alt="One request, end to end: the agents call one shared client, which checks an exact and a semantic cache, walks a chain of nine model tiers (local, Colibri, free, OpenRouter, Groq, NVIDIA, DeepSeek flash and pro, Claude) (local, Colibri, free, OpenRouter, Groq, NVIDIA, DeepSeek flash and pro, Claude), skips providers whose circuit breaker is open, runs a supervisor over weak output, and appends every call to a ledger that a dashboard rebuilds nightly. Readout: 34 bots on a schedule, 8 model tiers, 5,790 logged calls, 109 days of ledger." />

[**jurassic-park**](https://github.com/Jrudani21/jurassic-park) is the whole thing in one repo: 22 agents behind that client, a cache in three layers, breakers that fail one job instead of the run. It ships with [the dashboard](https://jrudani21.github.io/jurassic-park/): the live readout, the park console and the budget ledger.

## Data work

- **[Medicare fraud detector](https://github.com/Jrudani21/medicare-fraud-detector)** finds providers billing from a US address and a foreign country at the same time, in SQL, on a [live Streamlit app](https://medicare-fraud-detector.streamlit.app/).
- **[COVID-19 dashboard](https://github.com/Jrudani21/covid-dashboard)** tracks cases and deaths with Plotly choropleths.
- **[QLoRA fine-tuning](https://github.com/Jrudani21/llm-finetune)** fits an instruction model into 8 GB of VRAM, with a dataset review gate and an Ollama export.

<img src="assets/medicare-app.png" alt="The fraud detector running: 2,000 providers, 200 flagged, 136 high risk, 854,792 dollars at risk, with bar charts of flagged providers by country and average charge inflation" />

*The detector on 2,000 providers: 200 flagged, 136 high risk, $854,792 at risk.*

The statistical foundations are still here, because an analyst should be able to show them: [linear models and ANOVA](https://github.com/Jrudani21/palmer-penguins-linear-models), [logistic regression with ROC/AUC](https://github.com/Jrudani21/telco-churn-logistic-regression), [Poisson and negative binomial count models](https://github.com/Jrudani21/bike-share-demand-count-regression), [ARIMA forecasting](https://github.com/Jrudani21/air-passengers-timeseries).

## Elsewhere

[LinkedIn](https://www.linkedin.com/in/janakrudani21) · [Portfolio](https://jrudani21.github.io) · [Jurassic Park](https://jrudani21.github.io/jurassic-park/)
