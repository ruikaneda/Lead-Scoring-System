# 🎤 Interview Prep

Practice questions and strong sample answers. Read them, then **rewrite them in
your own words** — interviewers can tell a memorized script from real
understanding.

> 📝 Sample answers use example figures. Replace with your verified numbers.

---

## 🗣️ The 30-Second Pitch (learn the shape, not the words)

> "I built a lead-scoring model in Python with scikit-learn on about 9,000 sales
> leads. It's a logistic regression that predicts how likely each lead is to
> convert and gives them a score from 0 to 100, so the sales team can call the
> hottest leads first. It reached about 0.85 ROC-AUC, and prioritizing by score
> roughly doubled the expected hit rate versus calling leads at random. The
> biggest drivers were website engagement and occupation."

---

## Category 1 — About the Project

**Q: Walk me through this project.**
A: Business problem (too many leads, limited sales time) → approach (clean data,
train logistic regression, score and rank leads) → result (strong ROC-AUC, a
ranked call list) → impact (better prioritization than random). Keep it under 90
seconds.

**Q: Why logistic regression instead of a fancier model?**
A: It's fast, reliable for yes/no problems, and — most importantly —
*interpretable*. I can show the sales and marketing teams exactly which factors
drive conversion. A black-box model would score leads but wouldn't explain why,
which matters for adoption. I could try random forest or XGBoost next to compare.

**Q: What was the hardest part?**
A: Cleaning. The data had "Select" values that were really missing data, ID
columns that had to go, and columns that were mostly empty. Getting the cleaning
logic right so the model trained on meaningful features was most of the work —
which is realistic, since data cleaning is most of real analytics.

---

## Category 2 — Machine Learning Concepts

**Q: What does logistic regression actually predict?**
A: A probability between 0 and 1 that the answer is "yes" — here, that a lead
converts. I multiply it by 100 to make an intuitive 0–100 lead score.

**Q: Why split into training and testing sets?**
A: To check the model on data it has never seen. If I tested on the same data it
learned from, it could just memorize and look artificially good. I used a 70/30
split so the test score reflects real-world performance.

**Q: What's the difference between precision and recall?**
A: Precision = of the leads I flagged as converters, how many actually did.
Recall = of the leads that actually converted, how many I caught. For a sales
team with limited time, precision on the top leads matters most — I want the
calls they make to pay off.

**Q: Why is ROC-AUC the key metric here?**
A: Because this is a *ranking* problem, not just a yes/no problem. The whole
point is to sort leads from hottest to coldest. ROC-AUC measures exactly that —
how well the model ranks a random converter above a random non-converter. 0.5 is
random, 1.0 is perfect; I got ~0.85.

**Q: What is one-hot encoding and why did you use it?**
A: Models need numbers, not text. One-hot encoding turns a category like "Lead
Source = Google" into a 0/1 column. It lets the model use categorical
information without pretending the categories have a numeric order.

**Q: Did you scale the data? Why?**
A: Yes, with MinMax scaling to a 0–1 range, so a big column like "time on
website" (thousands of seconds) doesn't overpower small columns just because of
its units.

---

## Category 3 — Business / "So What"

**Q: How does this actually help the business?**
A: It turns a giant, unsorted pile of leads into a ranked call list. Reps spend
their limited time on the leads most likely to buy, so the same team converts
more customers without working more hours.

**Q: How did you get the "30% improvement" number?**
A: I compared the baseline conversion rate — what you'd get calling leads at
random — to the precision on the model's top-scored leads. The difference,
divided by the baseline, is the lift. I used the real numbers from my output, not
an assumption. *(Be ready to state your actual figures.)*

**Q: How would you measure success after deploying this?**
A: Track the conversion rate of the High Priority tier versus the old
arrival-order approach over a few weeks, and watch whether reps close more with
the same number of calls.

**Q: What would you do next?**
A: Compare logistic regression against random forest and XGBoost, tune the score
threshold for the tiers, add lead-source cost data to optimize marketing ROI,
and set up quarterly re-training so the model stays current.

---

## Category 4 — Curveballs

**Q: How do you know the model isn't overfitting?**
A: I evaluate on the 30% test set the model never saw. If training and test
performance are close, it's generalizing rather than memorizing. Logistic
regression is also a relatively simple model, so it's less prone to overfitting
than complex ones.

**Q: This is a public dataset — is that a limitation?**
A: Yes, and I'd say so honestly. Real data would be messier and would need
ongoing refreshes and validation. But the workflow — clean, encode, train,
evaluate, score, recommend — is exactly what I'd do on the job.

**Q: What if the business cares more about not missing buyers than saving time?**
A: Then I'd optimize for recall instead of precision — lower the score threshold
so more potential buyers get contacted, accepting more wasted calls in exchange
for missing fewer real converters. The right balance depends on the cost of a
call versus the value of a conversion.

---

## ✅ Confidence Checklist

- [ ] I can give the 30-second pitch without notes
- [ ] I can explain logistic regression, ROC-AUC, and precision vs. recall
- [ ] I know my real metrics and where they came from
- [ ] I can explain how I calculated the "improvement" number
- [ ] I can run the script live and show the scored lead list
- [ ] I can name one limitation and one next step

---

> 💪 **Biggest tip:** Interviewers care less about perfect ML theory and more
> about whether you can turn a model into a business decision. Always land on the
> impact: *the sales team calls the right leads first.*
