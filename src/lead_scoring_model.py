"""
============================================================================
 LEAD SCORING SYSTEM  |  Logistic Regression with scikit-learn
============================================================================
 What this program does (in plain English):
   1. Loads a spreadsheet of sales leads.
   2. Cleans the data automatically.
   3. Trains a logistic regression model to predict which leads convert.
   4. Reports how accurate the model is.
   5. Gives every lead a "Lead Score" from 0-100 (higher = hotter lead).
   6. Saves the scored leads and charts so the sales team can act on them.

 You do NOT need to change the code to run it. Just set the file name below
 if yours is different, then run the file. See how_to_run.md for steps.
============================================================================
"""

# ---------------------------------------------------------------------------
# 1. IMPORT THE TOOLS WE NEED
# ---------------------------------------------------------------------------
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # lets charts save to files without a pop-up window
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report, roc_curve
)

# ---------------------------------------------------------------------------
# 2. SETTINGS  ->  (the only part you might edit)
# ---------------------------------------------------------------------------
DATA_FILE   = "data/Leads.csv"   # <- change to your file name if different
TARGET_COL  = "Converted"        # <- the column we predict (1 = converted, 0 = not)
OUTPUT_DIR  = "output"           # where results are saved
IMAGES_DIR  = "images"           # where charts are saved
TEST_SIZE   = 0.30               # 30% of data held back to test the model
RANDOM_SEED = 42                 # keeps results repeatable

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# 3. LOAD THE DATA
# ---------------------------------------------------------------------------
print("=" * 60)
print("STEP 1: Loading data...")
if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(
        f"\nCould not find '{DATA_FILE}'.\n"
        f"-> Download the dataset and put the CSV in the 'data' folder,\n"
        f"   then set DATA_FILE at the top of this script to match its name."
    )

df = pd.read_csv(DATA_FILE)
df.columns = df.columns.str.strip()  # remove accidental spaces in column names
print(f"Loaded {df.shape[0]:,} rows and {df.shape[1]} columns.")


# ---------------------------------------------------------------------------
# 4. CLEAN THE DATA (done automatically)
# ---------------------------------------------------------------------------
print("=" * 60)
print("STEP 2: Cleaning data...")

# 4a. In this kind of dataset, 'Select' means the user picked nothing.
#     Treat it as missing.
df = df.replace("Select", np.nan)

# 4b. Make sure the target column exists.
if TARGET_COL not in df.columns:
    raise KeyError(
        f"\nThe target column '{TARGET_COL}' was not found.\n"
        f"Columns available: {list(df.columns)}\n"
        f"-> Set TARGET_COL at the top of this script to the correct name."
    )

# 4c. Drop obvious ID columns (they don't help prediction).
id_like = [c for c in df.columns
           if "id" in c.lower() or "number" in c.lower() or "prospect" in c.lower()]
df = df.drop(columns=id_like, errors="ignore")
if id_like:
    print(f"  Dropped ID-style columns: {id_like}")

# 4d. Drop columns that are mostly empty (more than 45% missing).
missing_frac = df.isna().mean()
too_empty = missing_frac[missing_frac > 0.45].index.tolist()
too_empty = [c for c in too_empty if c != TARGET_COL]
df = df.drop(columns=too_empty, errors="ignore")
if too_empty:
    print(f"  Dropped mostly-empty columns: {too_empty}")

# 4e. Separate the answer (y) from the features (X).
y = df[TARGET_COL].astype(int)
X = df.drop(columns=[TARGET_COL])

# 4f. Split columns into numbers vs categories.
numeric_cols     = X.select_dtypes(include=["number"]).columns.tolist()
categorical_cols = X.select_dtypes(exclude=["number"]).columns.tolist()

# 4g. Drop very high-cardinality text columns (too many unique values to be useful).
high_card = [c for c in categorical_cols if X[c].nunique() > 30]
X = X.drop(columns=high_card, errors="ignore")
categorical_cols = [c for c in categorical_cols if c not in high_card]
if high_card:
    print(f"  Dropped high-variety text columns: {high_card}")

# 4h. Fill in the remaining blanks.
for c in numeric_cols:
    X[c] = X[c].fillna(X[c].median())          # numbers -> median
for c in categorical_cols:
    X[c] = X[c].fillna("Unknown")              # categories -> 'Unknown'

# 4i. Turn categories into 0/1 columns the model can read (one-hot encoding).
X = pd.get_dummies(X, columns=categorical_cols, drop_first=True)

# 4j. Scale everything to a 0-1 range so no single column dominates.
scaler = MinMaxScaler()
X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=X.columns, index=X.index)

print(f"  Final feature count after cleaning: {X_scaled.shape[1]} columns.")


# ---------------------------------------------------------------------------
# 5. SPLIT INTO TRAINING AND TESTING SETS
# ---------------------------------------------------------------------------
print("=" * 60)
print("STEP 3: Splitting into training and testing sets...")
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=TEST_SIZE, random_state=RANDOM_SEED, stratify=y
)
print(f"  Training rows: {len(X_train):,}  |  Testing rows: {len(X_test):,}")


# ---------------------------------------------------------------------------
# 6. TRAIN THE LOGISTIC REGRESSION MODEL
# ---------------------------------------------------------------------------
print("=" * 60)
print("STEP 4: Training the logistic regression model...")
model = LogisticRegression(max_iter=1000, random_state=RANDOM_SEED)
model.fit(X_train, y_train)
print("  Model trained.")


# ---------------------------------------------------------------------------
# 7. EVALUATE THE MODEL
# ---------------------------------------------------------------------------
print("=" * 60)
print("STEP 5: Evaluating the model...")

y_pred  = model.predict(X_test)
y_proba = model.predict_proba(X_test)[:, 1]   # probability of converting

accuracy  = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall    = recall_score(y_test, y_pred, zero_division=0)
f1        = f1_score(y_test, y_pred, zero_division=0)
roc_auc   = roc_auc_score(y_test, y_proba)

print(f"  Accuracy : {accuracy:0.3f}  (share of correct predictions)")
print(f"  Precision: {precision:0.3f}  (of leads we flagged, how many converted)")
print(f"  Recall   : {recall:0.3f}  (of real converters, how many we caught)")
print(f"  F1 score : {f1:0.3f}  (balance of precision & recall)")
print(f"  ROC-AUC  : {roc_auc:0.3f}  (overall ranking quality, 0.5=random,1.0=perfect)")

# Save the metrics to a text file you can copy into your README.
with open(os.path.join(OUTPUT_DIR, "model_metrics.txt"), "w") as f:
    f.write("LEAD SCORING MODEL - RESULTS\n")
    f.write("=" * 40 + "\n")
    f.write(f"Rows analyzed      : {df.shape[0]}\n")
    f.write(f"Features used      : {X_scaled.shape[1]}\n\n")
    f.write(f"Accuracy : {accuracy:0.3f}\n")
    f.write(f"Precision: {precision:0.3f}\n")
    f.write(f"Recall   : {recall:0.3f}\n")
    f.write(f"F1 score : {f1:0.3f}\n")
    f.write(f"ROC-AUC  : {roc_auc:0.3f}\n\n")
    f.write("Classification report:\n")
    f.write(classification_report(y_test, y_pred, zero_division=0))
print(f"  Saved metrics -> {OUTPUT_DIR}/model_metrics.txt")


# ---------------------------------------------------------------------------
# 8. MAKE CHARTS
# ---------------------------------------------------------------------------
print("=" * 60)
print("STEP 6: Saving charts...")

# 8a. Confusion matrix
cm = confusion_matrix(y_test, y_pred)
fig, ax = plt.subplots(figsize=(5, 4))
im = ax.imshow(cm, cmap="Blues")
ax.set_title("Confusion Matrix")
ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
ax.set_xticklabels(["Not Convert", "Convert"])
ax.set_yticklabels(["Not Convert", "Convert"])
for i in range(2):
    for j in range(2):
        ax.text(j, i, cm[i, j], ha="center", va="center",
                color="white" if cm[i, j] > cm.max() / 2 else "black", fontsize=14)
plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, "confusion_matrix.png"), dpi=150)
plt.close()

# 8b. ROC curve
fpr, tpr, _ = roc_curve(y_test, y_proba)
fig, ax = plt.subplots(figsize=(5, 4))
ax.plot(fpr, tpr, label=f"Model (AUC = {roc_auc:0.2f})")
ax.plot([0, 1], [0, 1], "--", color="gray", label="Random guess")
ax.set_title("ROC Curve")
ax.set_xlabel("False Positive Rate"); ax.set_ylabel("True Positive Rate")
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, "roc_curve.png"), dpi=150)
plt.close()

# 8c. Top drivers (largest model coefficients)
coef = pd.Series(model.coef_[0], index=X_scaled.columns).sort_values()
top = pd.concat([coef.head(8), coef.tail(8)])
fig, ax = plt.subplots(figsize=(7, 6))
colors = ["#c0392b" if v < 0 else "#27ae60" for v in top.values]
ax.barh(top.index, top.values, color=colors)
ax.set_title("Top Factors Pushing Leads Toward / Away From Converting")
ax.axvline(0, color="black", linewidth=0.8)
plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, "top_factors.png"), dpi=150)
plt.close()
print(f"  Saved 3 charts -> {IMAGES_DIR}/")


# ---------------------------------------------------------------------------
# 9. SCORE EVERY LEAD (0-100) AND SAVE FOR THE SALES TEAM
# ---------------------------------------------------------------------------
print("=" * 60)
print("STEP 7: Scoring every lead...")

all_scores = model.predict_proba(X_scaled)[:, 1] * 100   # 0-100 scale

scored = pd.DataFrame({
    "Lead_Score": all_scores.round(1),
    "Actual_Converted": y.values
})

# Turn the score into an easy priority tier for the sales team.
def tier(score):
    if score >= 70:
        return "High Priority"
    elif score >= 40:
        return "Medium Priority"
    else:
        return "Low Priority"

scored["Priority"] = scored["Lead_Score"].apply(tier)
scored = scored.sort_values("Lead_Score", ascending=False).reset_index(drop=True)
scored.to_csv(os.path.join(OUTPUT_DIR, "scored_leads.csv"), index=False)

print("  Priority breakdown:")
print(scored["Priority"].value_counts().to_string())
print(f"  Saved scored leads -> {OUTPUT_DIR}/scored_leads.csv")

print("=" * 60)
print("DONE! Check the 'output' and 'images' folders for your results.")
print("=" * 60)
