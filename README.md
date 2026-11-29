<!--
  Direction: quiet instrument (newsprint and brass).
  Type is Stack Sans, converted to outlines because GitHub strips @font-face
  and every system font is a compromise. Both plates are generated:
      python assets/make_assets.py
  Stack Sans is licensed under the SIL Open Font License.
-->
<img src="assets/hero.svg" alt="Janak Rudani, data analyst in Winnipeg" />

I'm a data analyst in Winnipeg. I build AI agents that run unattended, then keep the books on them. Every run records its model, tokens, latency and verdict, and a dashboard rebuilds those numbers nightly from the usage table.

I care more about the accounting than the demo. When a lane dies it fails loudly, instead of quietly billing me.

## Work

- **[Sure?](https://github.com/Jrudani21/sure)** is plain-language safety cards for Claude Code. It explains a risky command before you approve it, which matters more than the approval itself. MIT, 1,300+ tests.
- **[escalation-bench](https://github.com/Jrudani21/escalation-bench)** asks when a free model needs a critic: five coding tasks, hidden-test scoring, and no model allowed to judge another. [The case study](https://jrudani21.github.io/case-study-escalation.html) has the numbers.
- **[nl-playwright-gen](https://github.com/Jrudani21/nl-playwright-gen)** turns a plain-English requirement into a real Playwright test, with a guard that catches fake passes.
- **[delivery-gate](https://github.com/Jrudani21/delivery-gate)** checks a data delivery against the order that was paid for. A self-reported manifest is not evidence.

## The fleet

<img src="assets/ledger.svg" alt="The fleet ledger: 34 scheduled bots, 17 on-demand agents, 8 model tiers, 13 public repositories" />

[**jurassic-park**](https://github.com/Jrudani21/jurassic-park) is the whole thing in one repo: scheduled bots and on-demand agents behind a shared zero-token client, a cache in three layers, a supervisor, and circuit breakers that fail one lane instead of the run. It ships with [the dashboard](https://jrudani21.github.io/jurassic-park/): species catalog, park console, run ledger.

The design constraint is the same one every analyst works under. If you cannot say what a run cost, you cannot say what it was worth.

## Data work

- **[Medicare fraud detector](https://github.com/Jrudani21/medicare-fraud-detector)** finds cross-country phantom billing in SQL and puts it on a [live Streamlit app](https://medicare-fraud-detector.streamlit.app/).
- **[COVID-19 dashboard](https://github.com/Jrudani21/covid-dashboard)** tracks cases, deaths and trends with Plotly choropleths.
- **[QLoRA fine-tuning](https://github.com/Jrudani21/llm-finetune)** fits an instruction model into 8 GB of VRAM, with a dataset review gate and an Ollama export.

The statistical foundations are still here, because an analyst should be able to show them: [linear models and ANOVA](https://github.com/Jrudani21/palmer-penguins-linear-models), [logistic regression with ROC/AUC](https://github.com/Jrudani21/telco-churn-logistic-regression), [Poisson and negative binomial count models](https://github.com/Jrudani21/bike-share-demand-count-regression), and [ARIMA forecasting](https://github.com/Jrudani21/air-passengers-timeseries).

## Tools

<img src="https://skillicons.dev/icons?i=py,r,ts,docker,postgres,git,linux&theme=light" alt="Python, R, TypeScript, Docker, PostgreSQL, Git, Linux" height="44" />

## Elsewhere

[LinkedIn](https://www.linkedin.com/in/janakrudani21) · [Portfolio](https://jrudani21.github.io) · [Jurassic Park](https://jrudani21.github.io/jurassic-park/)

---

Winnipeg, Manitoba. Available for data work.
