# 🧠 Model Explanation (Plain English)

This explains how the project works so you can describe it confidently — no math
degree required. Each part matches a step in `src/lead_scoring_model.py`.

---

## What is Logistic Regression?

Logistic regression is a model that answers **yes/no questions with a
probability**. Here the question is: *"Will this lead convert?"*

Instead of just saying "yes" or "no," it outputs a probability between 0 and 1
(for example, 0.82 = 82% likely to convert). We multiply that by 100 to get a
**lead score out of 100**.

> Think of it like a weighted scorecard: each piece of information about a lead
> (time on site, occupation, lead source…) either adds to or subtracts from
> their score, and the model learns the right weights from past data.

**Why logistic regression for this project?**
- It's simple, fast, and reliable for yes/no problems.
- It's **interpretable** — you can see which factors push a lead up or down,
  which matters when explaining results to a sales team.

---

## The 7 Steps the Program Follows

### Step 1 — Load the data
Reads the `Leads.csv` file into a table (like opening a spreadsheet in code).

### Step 2 — Clean the data
Real data is messy, so the program:
- Converts **"Select"** entries into blanks (they mean "nothing chosen").
- **Drops ID columns** (like Prospect ID) — they're unique per lead and don't
  predict anything.
- **Drops columns that are mostly empty** (more than 45% missing).
- **Fills in remaining blanks** — numbers get the median, categories get
  "Unknown."
- **Converts categories into numbers** using *one-hot encoding* (turning "Lead
  Source = Google" into a 0/1 column the model can read).
- **Scales** all values to a 0–1 range so no single column dominates.

### Step 3 — Split the data
Splits into **70% training** (to teach the model) and **30% testing** (to check
it on data it has never seen). This is how we know the model actually works and
isn't just memorizing.

### Step 4 — Train the model
The model studies the training data and learns the pattern between lead
characteristics and whether they converted.

### Step 5 — Evaluate the model
We test it on the 30% it never saw and measure:

| Metric | Plain-English meaning |
|--------|-----------------------|
| **Accuracy** | Of all predictions, how many were correct |
| **Precision** | Of the leads we flagged as "will convert," how many actually did |
| **Recall** | Of the leads that actually converted, how many we caught |
| **F1 score** | A single balance of precision and recall |
| **ROC-AUC** | How well the model *ranks* leads (0.5 = random, 1.0 = perfect). **This is the most important metric for a scoring system**, because the whole point is good ranking. |

### Step 6 — Make charts
- **Confusion matrix** — a 2×2 grid showing right vs. wrong predictions.
- **ROC curve** — a picture of how good the ranking is.
- **Top factors** — the features that most push leads toward or away from
  converting.

### Step 7 — Score every lead
The model assigns each lead a **0–100 score** and a **priority tier** (High /
Medium / Low), then saves a ranked list for the sales team.

---

## Precision vs. Recall (the one to understand)

- **High precision** = when we say "call this lead," we're usually right (few
  wasted calls).
- **High recall** = we catch most of the real buyers (few missed opportunities).

There's a trade-off. For a sales team with limited time, **precision on the top
leads** matters most — you want the leads you call to actually convert.

---

## What the "Top Factors" Chart Tells You

The chart shows which features most increase or decrease conversion likelihood.
Typical findings in this dataset:
- **More time spent on the website** strongly increases conversion. *(verify)*
- **Working Professionals** convert more than students. *(verify)*
- Certain **lead sources** (like references) convert better than others.
  *(verify)*

These are gold for the marketing team — they show where good leads come from.

---

> ✅ If you can explain these 7 steps and the precision/recall trade-off, you can
> confidently walk any interviewer through this project.
