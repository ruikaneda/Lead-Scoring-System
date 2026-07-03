# 🎯 Lead Scoring System | Python · scikit-learn

A machine learning project that predicts which sales leads are most likely to
convert, so a sales team can **focus its time on the hottest prospects first**.
Built in **Python** with a **logistic regression** model from **scikit-learn**.

> **Goal:** Score every lead from 0–100 and sort them into High / Medium / Low
> priority tiers, improving how the sales team prioritizes outreach.

---

## 🔎 Project Overview

| | |
|---|---|
| **Domain** | Sales & Marketing / Lead Conversion |
| **Problem type** | Binary classification (convert vs. not convert) |
| **Model** | Logistic Regression (scikit-learn) |
| **Language / Tools** | Python, pandas, scikit-learn, matplotlib |
| **Skills** | Data cleaning, feature engineering, model training & evaluation, business interpretation |
| **Deliverable** | A scored lead list + performance charts the sales team can act on |

---

## 📁 Repository Structure

```
Lead-Scoring-System/
├── README.md                    ← You are here (project summary)
├── business_problem.md          ← The business question this project answers
├── data_dictionary.md           ← What each column in the data means
├── how_to_run.md                ← Step-by-step run guide (for non-coders)
├── model_explanation.md         ← The ML explained in plain English
├── results_and_insights.md      ← What the model found
├── recommendations.md           ← Actions based on the results
├── resume_bullets.md            ← ATS-friendly resume bullets
├── interview_prep.md            ← Interview Q&A about this project
├── requirements.txt             ← The Python libraries needed
├── .gitignore                   ← Files Git should ignore
├── src/
│   └── lead_scoring_model.py    ← The main program (does everything)
├── data/                        ← Put the downloaded dataset here
└── images/                      ← Charts are saved here when you run the model
```

---

## 📥 Dataset

- **Source:** Lead Scoring dataset — X Education (public, free)
- **Download link:** https://www.kaggle.com/datasets/ashydv/leads-dataset
- **Alternative (simpler/cleaner):** https://www.kaggle.com/datasets/amritachatterjee09/lead-scoring-dataset
- **Rows:** ~9,240 | **Target column:** `Converted` (1 = converted, 0 = did not)

> A free Kaggle account is required to download. Save the CSV inside the `/data`
> folder and name it `Leads.csv` (or update the file name at the top of the
> script).

---

## ⚙️ Quick Start

```bash
# 1. Install the required libraries (one time)
pip install -r requirements.txt

# 2. Run the model
python src/lead_scoring_model.py
```

The program prints its progress, saves charts to `/images`, and writes a scored
lead list to `/output/scored_leads.csv`. Full beginner instructions are in
**how_to_run.md**.

---

## 📊 What the Model Produces

- **A performance report** — accuracy, precision, recall, and ROC-AUC
- **A scored lead list** — every lead ranked 0–100 with a priority tier
- **Three charts** — confusion matrix, ROC curve, and top conversion factors

---

## 📈 Example Results (replace with your own verified numbers)

> ⚠️ The numbers below are realistic **placeholders**. After you run the model,
> the real metrics are printed to the screen and saved to
> `output/model_metrics.txt`. Update these with your actual results.

- 🎯 **~80%** model accuracy *(example — verify)*
- 📊 **~0.85** ROC-AUC — strong ability to rank leads *(example — verify)*
- ⬆️ **~30%** improvement in outreach prioritization vs. contacting leads at
  random *(example — see `results_and_insights.md` for how to calculate your
  real lift)*

## 📸 Charts Preview

<!-- ⚠️ PLACEHOLDER: after you run the model, these images are created in /images.
     Uncomment the lines below (remove the <!-- and -->) to display them. -->
<!-- ![ROC Curve](images/roc_curve.png) -->
<!-- ![Top Factors](images/top_factors.png) -->

*Charts will appear here after you run the model.*

---

## 👤 Author

**[Your Name]** — Business Analytics Student
- LinkedIn: [your LinkedIn URL]
- Email: [your email]

---

*Built for learning and portfolio purposes using a public dataset.*
