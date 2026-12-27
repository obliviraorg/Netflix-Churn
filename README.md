<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=270&color=0:000000,50:7a0309,100:e50914&text=Netflix%20Churn%20Analysis&fontSize=52&fontColor=ffffff&fontAlignY=36&desc=What%20really%20drives%20churn%3F%20%C2%B7%20Team%20Cortex%20Prime&descSize=20&descAlignY=58&animation=fadeIn" width="100%" alt="banner"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=21&duration=3200&pause=900&color=E50914&center=true&vCenter=true&width=860&height=42&lines=19.9%25+of+users+have+churned;%241.47M+of+revenue+at+risk+a+year;No+feature+explains+churn;Fix+pricing%2C+define+churn%2C+run+experiments" alt="typing animation"/>

<img src="https://img.shields.io/badge/Users-50%2C000-141414?style=flat-square" alt="Users"/> <img src="https://img.shields.io/badge/Features-20-e50914?style=flat-square" alt="Features"/> <img src="https://img.shields.io/badge/Tests-29%20hypotheses-b20710?style=flat-square" alt="Tests"/> <img src="https://img.shields.io/badge/Slides-60-564D4D?style=flat-square" alt="Slides"/>

<sub>Exploratory data analysis · Python · Jupyter · Team Cortex Prime</sub>

</div>

> **Who churns on a streaming platform, why, and what should the business do about it?**

## ✨ At a glance

<div align="center">

| Users | Churn rate | Revenue at risk | Tests surviving | Best model AUC | Pricing mismatch |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **50,000** | **19.9%** | **$1.47M / yr** | **0 of 29** | **0.50** | **67%** |

</div>

## 🎯 The project

<table>
<tr>
<td width="50%" valign="top">

**❓ Question**

Who churns on a streaming platform, **why**, and what should the business do about it?

</td>
<td width="50%" valign="top">

**🛠️ Approach**

- Quality checks and four derived features
- Univariate → bivariate → multivariate → tenure cohorts
- Zero-based charts with 95% confidence intervals
- Holm-corrected tests, permutation segment scan, ML models, power analysis
- Pricing and churn-label integrity audit

</td>
</tr>
</table>

## 🔑 Key findings

```mermaid
xychart-beta
    title "Churn rate by group (%): about 20% everywhere"
    x-axis [Basic, Standard, Premium, New, Established, Veteran]
    y-axis "Churned users (%)" 0 --> 30
    bar [19.2, 20.1, 20.4, 20.4, 20.4, 19.6]
```

| # | Finding | Evidence | Why it matters |
|:-:|---|---|---|
| 1 | **Churn is large** | 19.9% (9,964 users) = $122K a month, $1.47M a year | Each 1 pp avoided ≈ $74K a year |
| 2 | **Usage doesn't explain it** | ≈ 20% in every tier, device, country, genre, tenure, watch-time and recency band (max |r| = 0.007) | No segment worth targeting |
| 3 | **Basic isn't riskier** | Basic 19.2% vs Premium 20.4% (Holm p = 0.91) | Price sensitivity not visible |
| 4 | **No thresholds or cliffs** | Watch-time scan gap ≤ 0.7 pp; cohorts 20.4 / 20.4 / 19.6% | Usage triggers won't work |
| 5 | **The null is rigorous** | 0 of 29 tests; permutation p = 0.83; AUC ≈ 0.50; 1.4 pp detectable | Not a lack of data |
| 6 | **Data integrity issues** | 33% pay their tier's fee (≈ $2.1M/yr gross); 14% of churners logged in within 7 days | Fix billing and the churn label |

## 💡 Recommendations

1. Audit the tier-to-price mapping (refund over-charged, review under-charged accounts).
2. Do not build retention targeting on usage thresholds, tier, device or demographics.
3. Define churn precisely and reconcile it with last login.
4. Instrument real drivers: payment failures, price changes, plan switches, support contacts, cancel reasons.
5. Run randomised retention experiments (≈ 6,000 users per arm detect a 2 pp reduction).

## 🧭 How we did it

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

<details>
<summary><b>🧪 Good to know: data notes & limitations</b></summary>

- Dataset is simulated (per its description); variables behave as if generated independently, so conclusions describe this file, not Netflix itself.
- The price ladder 7.99 / 12.99 / 15.99 is inferred from the three observed fees.
- `churned` has no date, so tenure analysis shows who churned, not when.
- Absence of evidence is not proof: effects below ≈ 1.5–2.5 pp could still exist.

</details>

## 🗂️ What's inside

```text
├── data/           original dataset (50,000 rows)
├── notebooks/      executed analysis notebook
├── report/         PDF project report
├── presentation/   60-slide deck, lecture script, short pitch
├── figures/        all charts + key metrics
└── requirements.txt
```

## ▶️ Run it

```bash
pip install -r requirements.txt
cd notebooks
jupyter nbconvert --to notebook --execute --inplace netflix_user_behavior_eda.ipynb
```

## 🛠️ Tech stack

<div align="center">

<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/> <img src="https://img.shields.io/badge/pandas-data%20wrangling-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas"/> <img src="https://img.shields.io/badge/NumPy-maths-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy"/> <img src="https://img.shields.io/badge/SciPy-statistics-8CAAE6?style=flat-square&logo=scipy&logoColor=white" alt="SciPy"/> <img src="https://img.shields.io/badge/statsmodels-regression-2a9d8f?style=flat-square" alt="statsmodels"/> <img src="https://img.shields.io/badge/scikit--learn-ML%20check-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn"/> <img src="https://img.shields.io/badge/Matplotlib-charts-11557c?style=flat-square" alt="Matplotlib"/> <img src="https://img.shields.io/badge/Seaborn-charts-4c72b0?style=flat-square" alt="Seaborn"/> <img src="https://img.shields.io/badge/Jupyter-notebook-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter"/>

</div>

## 👥 Team Cortex Prime

<div align="center">

| Member | Department | Stage |
|:---:|:---:|---|
| **Adrish Kumar Banerjee** | IT | Introduction & univariate |
| **Nidhi Pasi** | CSE | Bivariate analysis |
| **Agnibesh Maity** | CSE | Multivariate & cohort analysis |
| **Aditi Das** | IT | Statistical rigor & conclusion |

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&height=110&color=0:000000,50:7a0309,100:e50914&section=footer" width="100%" alt="footer"/>
