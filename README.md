<!--
  Direction: quiet instrument (newsprint and brass).
  Type is Stack Sans, converted to outlines because GitHub strips @font-face.
  Plates are generated: python assets/make_assets.py
  Stack Sans is licensed under the SIL Open Font License.
-->
# Janak Rudani

<img src="assets/hero.svg" alt="Data analyst in Winnipeg. I build AI agents that run unattended, then keep the books on them." />

Every run records its model, tokens, latency and verdict. A dashboard rebuilds those numbers nightly from the usage table, so the fleet can be audited instead of admired.

When a job fails, I hear about it before it costs me anything. That is the whole design constraint.

## Work

- **[Sure?](https://github.com/Jrudani21/sure)** explains a risky command before you approve it. Plain-language safety cards for Claude Code. MIT, 1,300+ tests.
- **[escalation-bench](https://github.com/Jrudani21/escalation-bench)** asks when a free model needs a critic: five coding tasks, hidden-test scoring, no model judging another. [The case study](https://jrudani21.github.io/case-study-escalation.html) has the numbers.
- **[nl-playwright-gen](https://github.com/Jrudani21/nl-playwright-gen)** turns a plain-English requirement into a real Playwright test, with a guard against fake passes.
- **[delivery-gate](https://github.com/Jrudani21/delivery-gate)** checks a data delivery against the order that was paid for. A manifest that reports itself is not evidence.

## The fleet

<img src="assets/ledger.svg" alt="The fleet ledger: 34 scheduled bots, 17 on-demand agents, 8 model tiers, 13 public repositories" />

[**jurassic-park**](https://github.com/Jrudani21/jurassic-park) is the whole thing in one repo: scheduled bots and on-demand agents behind a shared zero-token client, a cache in three layers, a supervisor, and circuit breakers that fail one job instead of the run. It ships with [the dashboard](https://jrudani21.github.io/jurassic-park/): species catalog, park console, run ledger.

## Data work

- **[Medicare fraud detector](https://github.com/Jrudani21/medicare-fraud-detector)** finds providers billing from a US address and a foreign country at the same time, in SQL, on a [live Streamlit app](https://medicare-fraud-detector.streamlit.app/).
- **[COVID-19 dashboard](https://github.com/Jrudani21/covid-dashboard)** tracks cases and deaths with Plotly choropleths.
- **[QLoRA fine-tuning](https://github.com/Jrudani21/llm-finetune)** fits an instruction model into 8 GB of VRAM, with a dataset review gate and an Ollama export.

<img src="assets/medicare-app.png" alt="The fraud detector running: 2,000 providers, 200 flagged, 136 high risk, 854,792 dollars at risk, with bar charts of flagged providers by country and average charge inflation" />

*The detector on 2,000 providers: 200 flagged, 136 high risk, $854,792 at risk.*

The statistical foundations are still here, because an analyst should be able to show them: [linear models and ANOVA](https://github.com/Jrudani21/palmer-penguins-linear-models), [logistic regression with ROC/AUC](https://github.com/Jrudani21/telco-churn-logistic-regression), [Poisson and negative binomial count models](https://github.com/Jrudani21/bike-share-demand-count-regression), [ARIMA forecasting](https://github.com/Jrudani21/air-passengers-timeseries).

## Elsewhere

<img src="https://skillicons.dev/icons?i=py,r,ts,docker,postgres,git,linux&theme=light" alt="Python, R, TypeScript, Docker, PostgreSQL, Git, Linux" height="40" />

[LinkedIn](https://www.linkedin.com/in/janakrudani21) · [Portfolio](https://jrudani21.github.io) · [Jurassic Park](https://jrudani21.github.io/jurassic-park/)
