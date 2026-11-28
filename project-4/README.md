# 📩 Message Intelligence System

### Spam vs Legitimate Message Classification using KNN, SVM & Naive Bayes

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

**⏱️ Duration:** 6 Hours

---

## 🔗 Quick Links

| Resource | Link |
|---|---|
| 🚀 Live Streamlit App | [Open App](<YOUR_STREAMLIT_APP_URL>) |
| 🎥 Video Explanation | [Watch Video](<YOUR_GOOGLE_DRIVE_OR_YOUTUBE_UNLISTED_LINK>) |
| 📓 Jupyter Notebook | [notebook.ipynb](./notebook.ipynb) |
| 📄 Theory Document (PDF) | [theory_concepts.pdf](./theory_concepts.pdf) |

---

## 🎯 Objective

The objective of this project is to design a **classification system** that identifies whether incoming digital messages are **Spam or Legitimate**. The project combines **probability theory** with **distance-based (KNN), margin-based (SVM) and probabilistic (Naive Bayes) classifiers**, and analyzes how different assumptions affect model performance.

---

## 📝 Problem Statement

A communication security company wants to build a **Message Intelligence System** that automatically classifies user messages as:

- `0` → ✅ Legitimate Message
- `1` → 🚨 Spam Message

The dataset contains message-related features extracted from text (numerical summaries) and user behavior signals. Multiple classification models are built, compared and explained using **probability concepts**.

---

## 📊 Dataset

The dataset (`message_data.csv`, 3000 rows) is **synthetically generated** to match the features given in the project brief, with realistic correlations and 3% label noise.

| Feature | Description |
|---|---|
| `Message_Length` | Number of characters in the message |
| `Num_Special_Chars` | Count of special characters |
| `Num_URLs` | Number of URLs in the message |
| `Keyword_Freq_Score` | Spam keyword frequency score (0–1) |
| `Sender_Activity_Score` | Sender activity behavior score (0–1) |
| `Hour_Of_Day` | Time the message was sent (0–23) |
| `Is_Weekend` | 1 if sent on weekend, else 0 |
| `Spam_Label` | 🎯 **Target** (0 = Legitimate, 1 = Spam) |

---

## 🗂️ Project Structure

```
message-intelligence-system/
│
├── 📓 notebook.ipynb          # Complete implementation (Parts A–G)
├── 🚀 app.py                  # Streamlit web application
├── 📦 models.pkl              # Saved scaler + trained models
├── 📊 message_data.csv        # Dataset
├── 📄 theory_concepts.pdf     # Theory definitions
├── 📋 requirements.txt        # Dependencies
└── 📘 README.md               # Project documentation
```

---

## 🧭 Project Workflow (Instruction-wise)

### 🧠 Part A: Probability & Conceptual Foundation
- Conditional Probability: `P(A|B) = P(A ∩ B) / P(B)`
- Bayes' Theorem: `P(A|B) = P(B|A) × P(A) / P(B)` and its role in classification
- Naive Bayes assumptions (conditional independence, Gaussian distribution)
- Working principle of **KNN** and **SVM**

### 🧪 Part B: Dataset Understanding & Preparation
- Identified input features and target (`Spam_Label`)
- EDA: missing values, class distribution, correlation heatmap
- Scaling using `StandardScaler` (fit on train only to avoid data leakage)
- Stratified **80/20 train-test split**

### 📊 Part C: Baseline Model – K-Nearest Neighbors
- Tested K from 1 to 30 and selected the best K
- Compared **Euclidean, Manhattan and Chebyshev** distance metrics
- Analyzed misclassified messages and confusion matrix

### ⚙️ Part D: Support Vector Machine
- Implemented **Linear, RBF and Polynomial** kernels
- Analyzed **margin and support vectors** with a 2D decision boundary plot
- Compared SVM performance with KNN

### 🧮 Part E: Naive Bayes & Probability
- Implemented **Gaussian Naive Bayes**
- Manually computed conditional probabilities (e.g. `P(Spam | URL present)`)
- Applied Bayes' Theorem manually and matched it with `predict_proba`
- Compared theoretical probabilities with model predictions

### 📈 Part F: Model Comparison & Evaluation
- Metrics: **Accuracy, Precision, Recall, F1 Score**
- Compared **KNN vs SVM vs Naive Bayes**
- Identified best model for **high precision** and **high recall**

### 📑 Part G: Final Analysis & Reporting
- Strengths and weaknesses of each classifier
- Impact of probability assumptions in Naive Bayes
- Trade-offs between interpretability and performance
- Business recommendation for real-world deployment

---

## 🏆 Results

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---|---|---|---|
| KNN (K=`<best_k>`) | `<value>` | `<value>` | `<value>` | `<value>` |
| SVM (`<kernel>`) | `<value>` | `<value>` | `<value>` | `<value>` |
| Naive Bayes | `<value>` | `<value>` | `<value>` | `<value>` |

- 🎯 **Best for High Precision:** `<model name>`
- 🔍 **Best for High Recall:** `<model name>`
- 🥇 **Best Overall (F1):** `<model name>`

---

## 🖼️ Screenshots

| Class Distribution | Correlation Heatmap |
|---|---|
| ![](screenshots/class_distribution.png) | ![](screenshots/heatmap.png) |

| KNN: Accuracy vs K | SVM Margin & Support Vectors |
|---|---|
| ![](screenshots/knn_k_plot.png) | ![](screenshots/svm_margin.png) |

| Model Comparison | Streamlit App |
|---|---|
| ![](screenshots/model_comparison.png) | ![](screenshots/streamlit_app.png) |

---

## ⚖️ Strengths & Weaknesses

| Model | ✅ Strengths | ⚠️ Weaknesses |
|---|---|---|
| **KNN** | Simple, no training, easy to understand | Slow on large data, sensitive to scaling and K |
| **SVM** | Strong margin-based boundary, robust to noise | Harder to interpret, needs tuning (C, kernel) |
| **Naive Bayes** | Very fast, gives class probabilities | Assumes feature independence |

---

## 💼 Business Recommendation

- Deploy the model with the **best F1 score** as the main spam filter.
- If blocking genuine messages is costly (e.g. bank OTPs), prefer the **high-precision** model.
- If security is the top priority, prefer the **high-recall** model.
- Retrain regularly, since spammers keep changing their patterns.

---

## ▶️ How to Run Locally

```bash
# 1️⃣ Clone the repository
git clone <YOUR_GITHUB_REPO_URL>
cd message-intelligence-system

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ Run the Streamlit app
streamlit run app.py
```

To re-run the analysis, open `notebook.ipynb` in Jupyter and use **Restart & Run All**.

---

## 🛠️ Tech Stack

`Python` • `Pandas` • `NumPy` • `Matplotlib` • `Seaborn` • `Scikit-learn` • `SciPy` • `Joblib` • `Streamlit`

---

## 🎥 Video Explanation

👉 **[Watch the video here](https://drive.google.com/file/d/1K0MkQun4yKfHXGdiWipNUotfIqCTg4Hz/view?usp=sharing)**

---

## ✅ Submission Checklist

- [x] Jupyter Notebook with all tasks (Restart & Run All clean)
- [x] Labeled charts with interpretations
- [x] Live Streamlit app URL
- [x] Theory concepts PDF
- [x] Screenshots
- [x] Video explanation link
- [x] Clear README.md

---

