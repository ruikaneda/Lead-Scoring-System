# ▶️ How to Run This Project (Beginner-Friendly)

You do **not** need coding experience. Follow these steps in order. It takes
about 15 minutes the first time.

---

## Step 1 — Install Python (one time)

Python is the free language this project runs on.

1. Go to https://www.python.org/downloads/
2. Click the big **Download Python** button.
3. Run the installer.
   - ⚠️ **On Windows:** on the first screen, **check the box that says "Add
     Python to PATH"** before clicking Install. This is important.
4. Finish the installation.

**Check it worked:**
- **Windows:** open the **Command Prompt** (search "cmd" in the Start menu).
- **Mac:** open the **Terminal** (search "Terminal" in Spotlight).
- Type this and press Enter:
  ```
  python --version
  ```
  If you see something like `Python 3.12.0`, you're good. (On Mac you may need
  `python3 --version`.)

---

## Step 2 — Download the Project

1. Download this repository from GitHub (green **Code** button → **Download
   ZIP**), or use the ZIP file you already have.
2. Unzip it. You now have a folder called `Lead-Scoring-System`.

---

## Step 3 — Download the Dataset

1. Go to https://www.kaggle.com/datasets/ashydv/leads-dataset
   (free Kaggle account required).
2. Download the file. It may be named `Leads.csv` or similar.
3. Move that CSV into the **`data`** folder inside `Lead-Scoring-System`.
4. Make sure it is named exactly **`Leads.csv`**.
   - If it has a different name, either rename it to `Leads.csv`, **or** open
     `src/lead_scoring_model.py` and change the line near the top:
     ```
     DATA_FILE = "data/Leads.csv"
     ```
     to match your file's name.

---

## Step 4 — Open a Terminal *Inside* the Project Folder

This is the step beginners find trickiest — here's the easy way:

- **Windows:** open the `Lead-Scoring-System` folder in File Explorer. Click the
  address bar at the top, type `cmd`, and press Enter. A black window opens
  already pointed at the folder.
- **Mac:** right-click the `Lead-Scoring-System` folder → **New Terminal at
  Folder**. (If you don't see that option, open Terminal, type `cd ` with a
  space, then drag the folder onto the window and press Enter.)

---

## Step 5 — Install the Required Libraries (one time)

In that terminal window, type this and press Enter:

```
pip install -r requirements.txt
```

(On Mac, use `pip3` if `pip` doesn't work.)

This downloads the free tools the project needs (pandas, scikit-learn,
matplotlib). Wait for it to finish — you'll see a lot of text; that's normal.

---

## Step 6 — Run the Model 🚀

Type this and press Enter:

```
python src/lead_scoring_model.py
```

(On Mac, use `python3` if needed.)

You'll see the program print its progress, step by step. When it finishes,
you'll see **"DONE!"**

---

## Step 7 — See Your Results

Two new things appear inside the project folder:

- **`output/scored_leads.csv`** — every lead scored 0–100 with a priority tier.
  Open it in Excel to see your ranked call list.
- **`output/model_metrics.txt`** — the model's accuracy and other scores. **Copy
  these numbers into your README** to replace the placeholder examples.
- **`images/`** — three charts: `confusion_matrix.png`, `roc_curve.png`, and
  `top_factors.png`. Add these to your README (see below).

---

## Step 8 — Put the Charts in Your README

1. In your GitHub repo, upload the three images from the `images` folder.
2. In `README.md`, find the placeholder chart lines and replace them with:
   ```
   ![ROC Curve](images/roc_curve.png)
   ![Top Factors](images/top_factors.png)
   ```

---

## 🧯 Troubleshooting

| Problem | Fix |
|---------|-----|
| `python is not recognized` (Windows) | You skipped "Add Python to PATH." Reinstall Python and check that box. |
| `pip is not recognized` | Try `python -m pip install -r requirements.txt` |
| `FileNotFoundError: data/Leads.csv` | The CSV isn't in the `data` folder, or the name doesn't match `DATA_FILE`. |
| `KeyError: 'Converted'` | Your file uses a different target column name. Set `TARGET_COL` at the top of the script. |
| Nothing happens / wrong folder | Make sure your terminal is *inside* the `Lead-Scoring-System` folder (Step 4). |
| Mac says `command not found: python` | Use `python3` and `pip3` instead. |

---

> ✅ Once it runs successfully, you have a real, working machine learning model
> — and real numbers to put on your resume.
