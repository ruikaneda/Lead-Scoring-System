# 📖 Data Dictionary

This explains the main columns in the **Lead Scoring (X Education)** dataset.
The full file has ~37 columns; the most important ones are listed below. The
model automatically ignores ID columns and columns that are mostly empty.

- **File name:** `Leads.csv`
- **Rows:** ~9,240 (one row per lead)
- **Target column:** `Converted`

---

## Target Column (what we predict)

| Column | Meaning |
|--------|---------|
| **Converted** | `1` = the lead became a paying customer, `0` = did not. This is the answer the model learns to predict. |

---

## Key Feature Columns (what the model learns from)

| Column | Type | Description |
|--------|------|-------------|
| Lead Origin | Category | How the lead entered the system (API, Landing Page, etc.) |
| Lead Source | Category | Where the lead came from (Google, Direct, Reference, etc.) |
| Do Not Email | Category | Whether the lead opted out of emails (Yes/No) |
| TotalVisits | Number | How many times the lead visited the website |
| Total Time Spent on Website | Number | Total seconds spent on the site (a strong signal) |
| Page Views Per Visit | Number | Average pages viewed per visit |
| Last Activity | Category | The lead's most recent action (Email Opened, SMS Sent, etc.) |
| Specialization | Category | The course area the lead is interested in |
| What is your current occupation | Category | Student, Working Professional, Unemployed, etc. |
| City | Category | The lead's city |
| A free copy of Mastering The Interview | Category | Whether they requested a free resource (Yes/No) |
| Last Notable Activity | Category | A notable recent interaction |

---

## Columns the Model Drops Automatically

| Column type | Why it's dropped |
|-------------|------------------|
| Prospect ID, Lead Number | ID codes — unique to each lead, no predictive value |
| Columns >45% empty | Too much missing data to be reliable |
| Very high-variety text columns | Too many unique values to be useful |

---

## About "Select" Values

Many category columns contain the word **"Select"**. This means the lead was
shown a drop-down menu but **didn't choose anything** — so it's really a *missing
value*, not a real category. The model automatically converts every "Select"
into a blank and then fills it in.

---

## Numbers to Know

| Term | Meaning |
|------|---------|
| Conversion rate | Share of leads that convert (~30–38% in this data) |
| Lead Score | The model's output: 0–100, higher = more likely to convert |
| Priority Tier | High (≥70), Medium (40–69), Low (<40) — for the sales team |

---

> ✅ You don't need to memorize every column — the script handles cleaning for
> you. This dictionary is here so anyone reading your project understands the
> data.
