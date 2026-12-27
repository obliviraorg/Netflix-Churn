<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=280&color=0:000000,50:7a0309,100:e50914&text=Netflix%20Churn%20Analysis&fontSize=54&fontColor=ffffff&fontAlignY=36&desc=What%20really%20drives%20churn%3F%20%7C%20Team%20Cortex%20Prime&descSize=22&descAlignY=58&animation=fadeIn" width="100%" alt="Netflix Churn Analysis"/>

<a href="#-all-project-files"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3200&pause=900&color=E50914&center=true&vCenter=true&width=820&height=45&lines=19.9%25+of+users+have+churned;%241.47M+of+revenue+at+risk+a+year;No+feature+explains+churn;Fix+pricing%2C+define+churn%2C+run+experiments" alt="typing animation"/></a>

<img src="https://img.shields.io/badge/Python-3.12-141414?style=for-the-badge&logo=python&logoColor=e50914" alt="Python"/> <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter"/> <img src="https://img.shields.io/badge/pandas-statsmodels_%2B_sklearn-e50914?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"/> <img src="https://img.shields.io/badge/Slides-60-b20710?style=for-the-badge" alt="Slides"/> <img src="https://img.shields.io/badge/Data-50,000 users-221f1f?style=for-the-badge" alt="Data"/>

**Who churns on a streaming platform, why, and what should the business do about it?**

[![Notebook](https://img.shields.io/badge/Jupyter_Notebook-open-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](notebooks/netflix_user_behavior_eda.ipynb) [![Report](https://img.shields.io/badge/PDF_Report-read-B30B00?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](report/Netflix_Churn_Report.pdf) [![Slides](https://img.shields.io/badge/60_Slides-download-D24726?style=for-the-badge&logo=microsoftpowerpoint&logoColor=white)](presentation/Cortex_Prime_Netflix_Churn_60_Slides.pptx?raw=true) [![Dataset](https://img.shields.io/badge/Dataset_CSV-download-2A9D8F?style=for-the-badge&logo=files&logoColor=white)](data/netflix_user_behavior_dataset.csv?raw=true)

</div>

---

## 📑 Contents
[Overview](#-overview) · [All project files](#-all-project-files) · [Key findings](#-key-findings) · [Gallery](#-visual-gallery) · [Methodology](#-methodology) · [Run it](#-run-it-yourself) · [Team](#-team)

---

## 🎯 Overview

A streaming platform loses about one in five users. We analysed **50,000 users and 20 behavioural, demographic and subscription features**, engineered the four recommended features, answered every question in the brief (univariate → bivariate → multivariate → tenure cohorts) and stress-tested each pattern with Holm-corrected hypothesis tests, a permutation segment scan, cross-validated ML models and a power analysis. All charts use zero-based axes with 95 % confidence intervals.

| Users | Churn rate | Revenue at risk | Tests surviving correction | Best model AUC | Pricing mismatch |
|---|---|---|---|---|---|
| **50,000** | **19.9%** | **$1.47M / yr** | **0 of 29** | **0.50** | **67% of accounts** |

## 📂 All project files

> Click any link to open it on GitHub. Use the **Download** links to save a file directly.

| | What | Open on GitHub | Download |
|---|---|---|---|
| 📊 | Dataset (original CSV, unchanged) | [data/netflix_user_behavior_dataset.csv](data/netflix_user_behavior_dataset.csv) | [⬇️](data/netflix_user_behavior_dataset.csv?raw=true) |
| 📓 | Jupyter notebook (executed, with all outputs) | [notebooks/netflix_user_behavior_eda.ipynb](notebooks/netflix_user_behavior_eda.ipynb) | [⬇️](notebooks/netflix_user_behavior_eda.ipynb?raw=true) |
| 📄 | Project report (PDF, 5 pages) | [report/Netflix_Churn_Report.pdf](report/Netflix_Churn_Report.pdf) | [⬇️](report/Netflix_Churn_Report.pdf?raw=true) |
| 🎞️ | Presentation: 60 slides (PowerPoint, animated) | [presentation/Cortex_Prime_Netflix_Churn_60_Slides.pptx](presentation/Cortex_Prime_Netflix_Churn_60_Slides.pptx) | [⬇️](presentation/Cortex_Prime_Netflix_Churn_60_Slides.pptx?raw=true) |
| 🧾 | Presentation: 60 slides (PDF) | [presentation/Cortex_Prime_Netflix_Churn_60_Slides.pdf](presentation/Cortex_Prime_Netflix_Churn_60_Slides.pdf) | [⬇️](presentation/Cortex_Prime_Netflix_Churn_60_Slides.pdf?raw=true) |
| 🎤 | Oral lecture script + examiner Q&A (PDF) | [presentation/Cortex_Prime_Oral_Lecture_Script.pdf](presentation/Cortex_Prime_Oral_Lecture_Script.pdf) | [⬇️](presentation/Cortex_Prime_Oral_Lecture_Script.pdf?raw=true) |
| 🎯 | Short pitch: 10 slides (PowerPoint) | [presentation/Netflix_Churn_Presentation.pptx](presentation/Netflix_Churn_Presentation.pptx) | [⬇️](presentation/Netflix_Churn_Presentation.pptx?raw=true) |
| 🧮 | Headline numbers (JSON) | [figures/key_metrics.json](figures/key_metrics.json) | [⬇️](figures/key_metrics.json?raw=true) |
| 📦 | Python requirements | [requirements.txt](requirements.txt) | [⬇️](requirements.txt?raw=true) |

## 🔑 Key findings

```mermaid
xychart-beta
    title "Churn rate by group (%): about 20% everywhere"
    x-axis [Basic, Standard, Premium, New, Established, Veteran]
    y-axis "Churned users (%)" 0 --> 30
    bar [19.2, 20.1, 20.4, 20.4, 20.4, 19.6]
```

- **Churn is large:** 19.9 % of users (9,964) churned, removing **≈ $122 K of monthly revenue (≈ $1.47 M a year)**. Each 1 pp avoided is worth ≈ $74 K a year.
- **No observable feature explains churn:** ≈ 20 % in every tier, device, country, genre, tenure cohort, watch-time and recency band (largest |r| = 0.007).
- **Basic tier is not riskier:** Basic 19.2 % vs Premium 20.4 % (≈ 1.2 pp, not significant after correction).
- **No watch-time or binge threshold** changes retention (largest gap 0.7 pp across every cut-off).
- **No lifecycle cliff:** New / Established / Veteran churn at 20.4 / 20.4 / 19.6 %.
- **Statistical proof of the null:** 0 of 29 hypotheses survive Holm correction; permutation scan p = 0.83; ML AUC ≈ 0.50; the study could detect a 1.4 pp tier gap.
- **Data-integrity findings:** only 33 % of accounts pay the fee that matches their tier (≈ $2.1 M a year gross misalignment); 14 % of “churned” users logged in within 7 days.

<details>
<summary><b>📌 Recommendations (click to expand)</b></summary>

1. Audit the tier-to-price mapping (refund over-charged, review under-charged accounts).
2. Do not build retention targeting on usage thresholds, tier, device or demographics.
3. Define churn precisely and reconcile it with last login.
4. Instrument real drivers: payment failures, price changes, plan switches, support contacts, cancel reasons.
5. Run randomised retention experiments (≈ 6,000 users per arm detect a 2 pp reduction).

</details>

<details>
<summary><b>🧪 Data-quality notes & limitations (click to expand)</b></summary>

- Dataset is simulated (per its description); variables behave as if generated independently, so conclusions describe this file, not Netflix itself.
- The price ladder 7.99 / 12.99 / 15.99 is inferred from the three observed fees.
- `churned` has no date, so tenure analysis shows who churned, not when.
- Absence of evidence is not proof: effects below ≈ 1.5–2.5 pp could still exist.

</details>

## 🖼️ Visual gallery

<table>
<tr><td width="50%" align="center"><a href="figures/06_tier_vs_churn.png"><img src="figures/06_tier_vs_churn.png" width="100%" alt="Tier and fee vs churn"/></a><br/><sub><b>Tier and fee vs churn</b> · <a href="figures/06_tier_vs_churn.png">open full size</a></sub></td><td width="50%" align="center"><a href="figures/07_watchtime_vs_churn.png"><img src="figures/07_watchtime_vs_churn.png" width="100%" alt="Watch time vs churn"/></a><br/><sub><b>Watch time vs churn</b> · <a href="figures/07_watchtime_vs_churn.png">open full size</a></sub></td></tr>
<tr><td width="50%" align="center"><a href="figures/11_churn_profiles.png"><img src="figures/11_churn_profiles.png" width="100%" alt="Multivariate churn profiles"/></a><br/><sub><b>Multivariate churn profiles</b> · <a href="figures/11_churn_profiles.png">open full size</a></sub></td><td width="50%" align="center"><a href="figures/16_tenure_churn.png"><img src="figures/16_tenure_churn.png" width="100%" alt="Tenure cohorts"/></a><br/><sub><b>Tenure cohorts</b> · <a href="figures/16_tenure_churn.png">open full size</a></sub></td></tr>
<tr><td width="50%" align="center"><a href="figures/19_hypothesis_register.png"><img src="figures/19_hypothesis_register.png" width="100%" alt="Hypothesis register"/></a><br/><sub><b>Hypothesis register</b> · <a href="figures/19_hypothesis_register.png">open full size</a></sub></td><td width="50%" align="center"><a href="figures/22_pricing_integrity.png"><img src="figures/22_pricing_integrity.png" width="100%" alt="Pricing integrity"/></a><br/><sub><b>Pricing integrity</b> · <a href="figures/22_pricing_integrity.png">open full size</a></sub></td></tr>
</table>

## 🧭 Methodology

```mermaid
flowchart LR
    A[📥 Raw CSV<br/>50,000 users] --> B[🧹 Quality checks]
    B --> C[🧬 Feature engineering]
    C --> D[📊 Univariate]
    D --> E[🔗 Bivariate]
    E --> F[🧩 Multivariate]
    F --> G[⏳ Tenure cohorts]
    G --> H[🧪 Holm tests · permutation scan · ML · power]
    H --> I[💡 Recommendations]
```

## 🗂️ Repository structure

```text
NetflixChurnInsights_TMP/
├── README.md
├── LICENSE
├── requirements.txt
├── data/netflix_user_behavior_dataset.csv
├── notebooks/netflix_user_behavior_eda.ipynb
├── report/Netflix_Churn_Report.pdf
├── presentation/
│   ├── Cortex_Prime_Netflix_Churn_60_Slides.pptx / .pdf
│   ├── Cortex_Prime_Oral_Lecture_Script.pdf
│   └── Netflix_Churn_Presentation.pptx / .pdf
└── figures/   # every chart + key_metrics.json
```

## ▶️ Run it yourself

```bash
git clone <this-repository-url>
cd NetflixChurnInsights_TMP
pip install -r requirements.txt
cd notebooks
jupyter nbconvert --to notebook --execute --inplace netflix_user_behavior_eda.ipynb
```

The notebook reads `../data/netflix_user_behavior_dataset.csv`, saves every chart to `../figures/` and writes `key_metrics.json`.

## 👥 Team

<div align="center">

**Team Cortex Prime**

</div>

| Member | Department | Stage presented |
|---|---|---|
| **Adrish Kumar Banerjee** | IT | Introduction & univariate |
| **Nidhi Pasi** | CSE | Bivariate analysis |
| **Agnibesh Maity** | CSE | Multivariate & cohort analysis |
| **Aditi Das** | IT | Statistical rigor & conclusion |

<img src="https://capsule-render.vercel.app/api?type=waving&height=120&color=0:000000,50:7a0309,100:e50914&section=footer" width="100%" alt="footer"/>

<p align="center"><sub>⭐ Made by Team Cortex Prime</sub></p>
