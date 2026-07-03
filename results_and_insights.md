# 📊 Results & Insights

What the model found, and — importantly — **how to calculate the real numbers**
for your resume so every claim is honest and defensible.

> ⚠️ **READ THIS FIRST:** The figures below are realistic **placeholders**. When
> you run the model, your real numbers print to the screen and save to
> `output/model_metrics.txt`. Replace every "(example — verify)" with your
> actual result.

---

## Model Performance (example — verify)

| Metric | Example Value | What it means |
|--------|--------------|----------------|
| Accuracy | ~80% | 4 out of 5 predictions correct |
| Precision | ~78% | Of leads flagged "will convert," ~78% did |
| Recall | ~78% | Of real converters, ~78% were caught |
| ROC-AUC | ~0.85 | Strong at *ranking* leads (0.5 = random, 1.0 = perfect) |

> These are typical results for logistic regression on this dataset. Yours may
> differ slightly — that's expected and fine.

---

## 🔑 The Headline: "30% Improvement in Prioritization"

Your resume bullet says the model *"improved outreach prioritization accuracy by
30%."* Here is exactly how to back that up with a real number.

**The idea:** Compare how well the sales team does calling leads **at random**
vs. calling the model's **top-scored leads**.

### The calculation

1. **Baseline (random calling):** the overall conversion rate.
   Example: ~38% of all leads convert. → calling at random ≈ **38% success**.

2. **Model (call top-scored leads):** the **precision** of the High Priority
   tier — i.e., of the leads the model ranks highest, what share convert.
   Example: ~78%. → calling top leads ≈ **78% success**.

3. **Improvement (lift):**
   ```
   Lift = (Model success − Baseline success) / Baseline success
        = (0.78 − 0.38) / 0.38
        ≈ 1.05  →  about a 100%+ improvement
   ```

> 💡 Depending on your real numbers, your lift might be 30%, 60%, or higher. **Use
> your actual computed number.** If you prefer the more conservative framing,
> you can state the improvement in *precision* points (e.g., "from ~38% to ~78%,
> roughly doubling the hit rate"). Either way, it's now a real, provable claim
> instead of a guess.

### Where to get these numbers
- **Baseline conversion rate:** the share of `1`s in the `Converted` column
  (the script's data covers this; you can also see it in Excel).
- **Model precision on top leads:** printed as **Precision** in the output, and
  reflected in the High Priority tier of `scored_leads.csv`.

---

## Business Insights (example — verify)

### Insight 1 — Website engagement is the strongest signal
Leads who spend more **time on the website** convert far more often. This is
usually the single most powerful predictor. *(verify with the Top Factors chart)*

### Insight 2 — Occupation matters
**Working Professionals** convert at a much higher rate than students or
unemployed leads — likely because they can afford the courses and see career
value. *(verify)*

### Insight 3 — Lead source quality varies a lot
Some sources (e.g., **references** and certain forms) produce far better leads
than others. Marketing spend should follow the sources that convert. *(verify)*

### Insight 4 — Most leads are low priority
Typically a large share of leads fall into **Low Priority**, confirming that the
sales team was spreading effort too thin. Focusing on High + Medium tiers
concentrates effort where it pays off. *(verify with the priority breakdown the
script prints)*

---

## 🧾 One-Paragraph Summary (for LinkedIn or your dashboard)

> *Built a logistic regression lead-scoring model in Python (scikit-learn) on
> ~9,240 leads, achieving ~0.85 ROC-AUC. The model scores each lead 0–100 and
> sorts them into priority tiers, so the sales team can call the hottest leads
> first. Prioritizing by score roughly doubled the expected conversion hit rate
> compared to contacting leads at random, and revealed website engagement and
> occupation as the top conversion drivers.* *(Replace the numbers with your
> verified figures.)*

---

> ✅ Every claim here can be traced to a number the script produces — which is
> exactly what makes it interview-proof.
