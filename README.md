<!--
  Direction: quiet instrument (newsprint and brass).
  Type is Stack Sans, converted to outlines because GitHub strips @font-face.
  Every plate is generated from real data: python assets/make_assets.py
  Stack Sans is licensed under the SIL Open Font License.
-->
# Janak Rudani

<img src="assets/hero.svg" alt="Data analyst in Winnipeg. I answer practical questions with statistics and build AI tools whose behaviour can be inspected. Open to data analyst and AI-tooling roles. A grid counts 5,790 model-usage records from 13 August to 29 November 2026 by weekday and hour, UTC-6; brass cells hold 300 or more." />

The grid is drawn from a usage ledger. Each record holds the model tier, model, token counts and estimated cost. Most records come from Ken, my desktop assistant; the rest come from the agents' shared client.

## Work

<img src="assets/work.svg" alt="Selected work. Sure?: explains a risky Claude Code command in plain language before you approve it; Python, MIT licence. escalation-bench: tests when a free model should ask a critic for help, five tasks scored against hidden tests; Python. nl-playwright-gen: writes and runs a Playwright test from a plain-English requirement and rejects a repair that weakens the assertion; TypeScript. delivery-gate: checks a data delivery against the order that was paid for; Python." />

**[Sure?](https://github.com/Jrudani21/sure)** · **[escalation-bench](https://github.com/Jrudani21/escalation-bench)** ([case study](https://jrudani21.github.io/case-study-escalation.html)) · **[nl-playwright-gen](https://github.com/Jrudani21/nl-playwright-gen)** · **[delivery-gate](https://github.com/Jrudani21/delivery-gate)**

## Data work

- **[Medicare cross-country billing](https://github.com/Jrudani21/medicare-fraud-detector)** flags providers who bill from a U.S. address and a foreign country in overlapping date windows, using an SQL self-join, then scores each flag. It runs on 9,936 synthetic claims in the CMS schema, in a [Streamlit app](https://medicare-fraud-detector.streamlit.app/).
- **[COVID-19 dashboard](https://github.com/Jrudani21/covid-dashboard)** maps cases per million by country with Plotly, from the public disease.sh API. Its historical feed ends in March 2023.
- **[QLoRA fine-tuning](https://github.com/Jrudani21/llm-finetune)** fine-tunes Qwen2.5-7B-Instruct in 4-bit on an 8 GB RTX 4060, from a 240-pair statistics dataset that a review script checks first, then exports the model to Ollama as GGUF.

<img src="assets/medicare-app.png" alt="The Medicare billing detector running on synthetic data: 2,000 providers, 200 flagged, 136 high risk, 854,792 dollars at risk, with bar charts of flagged providers by foreign country and average charge inflation by country" />

*Synthetic claims, so the counts and the dollar figure describe the generated data, not real providers. A flag is a lead for review, not proof of fraud.*

The statistical foundations are still here, because an analyst should be able to show them: [linear models and ANOVA](https://github.com/Jrudani21/palmer-penguins-linear-models), [logistic regression with ROC/AUC](https://github.com/Jrudani21/telco-churn-logistic-regression), [Poisson and negative binomial count models](https://github.com/Jrudani21/bike-share-demand-count-regression), [ARIMA forecasting](https://github.com/Jrudani21/air-passengers-timeseries).

## Elsewhere

[LinkedIn](https://www.linkedin.com/in/janakrudani21) · [Portfolio](https://jrudani21.github.io)
