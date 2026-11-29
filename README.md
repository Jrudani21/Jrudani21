<!--
  Design DNA: void canvas, red accent, cyan/violet, monospace labels.
  All graphics are generated, not hand-drawn: python assets/make_assets.py
  If a number changes, change it there and re-run, then commit the SVGs.
-->
<div align="center">

<img src="assets/banner.svg" alt="Janak Rudani, data analyst and AI agent tooling" />

<br>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/janakrudani21)
[![Portfolio](https://img.shields.io/badge/Portfolio-FF3131?logo=github&logoColor=white)](https://jrudani21.github.io)
[![Park site](https://img.shields.io/badge/Jurassic%20Park-0F5132?logo=github&logoColor=white)](https://jrudani21.github.io/jurassic-park/)

</div>

## What I actually do

I build AI agents that run unattended, then prove what they cost. **34 scheduled bots and 17 on-demand agents** share one zero-token LLM client: 8 model tiers, a semantic cache, a supervisor and circuit breakers. Six weeks of fleet traffic came to **$14.56**, with the free tiers and the local GPU at **$0.00**. Every call lands in a cost ledger that the dashboard rebuilds nightly from the authoritative usage table, not from a number someone typed into a slide.

<img src="assets/fleet.svg" alt="Fleet architecture: triggers, gateway, workers, evidence" />

<br>

## Start here

| Project | What it is |
|---|---|
| 🛡️ [**Sure?**](https://github.com/Jrudani21/sure) | Plain-language safety cards for Claude Code. It explains a risky command before you approve it. MIT, 1300+ tests. |
| 🧪 [**escalation-bench**](https://github.com/Jrudani21/escalation-bench) | When does a free model need a critic? Five coding tasks, hidden-test scoring, no model judging another. [Case study](https://jrudani21.github.io/case-study-escalation.html). |
| 🎭 [**nl-playwright-gen**](https://github.com/Jrudani21/nl-playwright-gen) | A plain-English requirement becomes a real Playwright test, with a guard against fake passes. |
| 📦 [**delivery-gate**](https://github.com/Jrudani21/delivery-gate) | Checks a data delivery against the order that was paid for. A self-reported manifest is not evidence. |

<br>

## The fleet

🦖 [**jurassic-park**](https://github.com/Jrudani21/jurassic-park) · [live dashboard](https://jrudani21.github.io/jurassic-park/)

The whole thing in one repo: 34 scheduled bots, 17 on-demand agents, a shared zero-token client with 8 model tiers, semantic cache, supervisor and circuit breakers. The dashboard ships with it: species catalog, park console, budget ledger, DNA-bank cache, refreshed nightly.

<br>

## Public work

<img src="assets/stack.svg" alt="13 public repositories counted by primary language" />

| Project | Stack | What it shows |
|---|---|---|
| 🦠 [COVID-19 Global Dashboard](https://github.com/Jrudani21/covid-dashboard) | Python · Streamlit · Plotly | Global tracker: cases, deaths, choropleth maps, time series |
| 🏥 [Medicare Fraud Detector](https://github.com/Jrudani21/medicare-fraud-detector) | SQL · Streamlit | Cross-country phantom billing detection and risk scoring, [live app](https://medicare-fraud-detector.streamlit.app/) |
| 🧠 [QLoRA Fine-Tuning](https://github.com/Jrudani21/llm-finetune) | Unsloth · QLoRA | 8 GB VRAM instruction tuning with a dataset review gate and Ollama export |
| 🐧 [Palmer Penguins](https://github.com/Jrudani21/palmer-penguins-linear-models) | R · Python | Linear models, ANOVA, ANCOVA |
| 📞 [Telco Churn](https://github.com/Jrudani21/telco-churn-logistic-regression) | R · Python | Logistic regression on 7,043 customers, odds ratios, ROC/AUC |
| 🚲 [Bike-Share Demand](https://github.com/Jrudani21/bike-share-demand-count-regression) | R · Python | Poisson and negative binomial count regression |
| ✈️ [Air Passengers](https://github.com/Jrudani21/air-passengers-timeseries) | R · Python | ARIMA and SARIMA forecasting |
| 🌐 [jrudani21.github.io](https://github.com/Jrudani21/Jrudani21.github.io) | HTML · JS | The portfolio site, built by hand |

<br>

## Toolbelt

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![R](https://img.shields.io/badge/R-276DC3?logo=r&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?logo=postgresql&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikit-learn&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?logo=ollama&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)

<br>

## Currently working on

- Scaling the fleet: new crews, tighter caching (semantic L2, prefix L3)
- Keeping the whole thing at **$0** with free tiers, local models and cache-first design
- Data work that ends in a dashboard someone actually opens

---

<div align="center">
  <sub>34 bots · 4 crews · 8 species · one very tired GPU</sub>
</div>
