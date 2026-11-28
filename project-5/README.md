# 🎓 Smart Outcome Predictor

### Ensemble Learning Based Student Outcome Prediction System

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikit-learn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-Boosting-green)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Why This Project](#-why-this-project)
- [Objectives](#-objectives)
- [Dataset Description](#-dataset-description)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Project Workflow](#-project-workflow)
- [Models Implemented](#-models-implemented)
- [Evaluation Metrics](#-evaluation-metrics)
- [Results](#-results)
- [Streamlit App](#-streamlit-app)
- [How to Run](#-how-to-run)
- [Video Explanation](#-video-explanation)
- [Key Learnings](#-key-learnings)
- [Business Impact](#-business-impact)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 📖 Project Overview

**Smart Outcome Predictor** is an ensemble-based machine learning system built for an EdTech analytics company. It solves two problems using student data:

| Task | Type | Target Variable | Description |
|---|---|---|---|
| 🎯 Task 1 | Classification | `completion_status` | Predict whether a student will **complete** the online course (0 = Not Completed, 1 = Completed) |
| 📈 Task 2 | Regression | `final_score` | Predict the **final performance score** of a student (0 to 100) |

---

## 💡 Why This Project

A single machine learning model often gives **unstable and less accurate** results. In this project, we combine many models using **ensemble learning** (Bagging, Boosting, Voting and Stacking) to get predictions that are **more accurate, stable and reliable**.

This helps the company to:
- 🔎 Find students who may **drop out** early
- 🤝 Give extra **support and mentoring** to weak students
- 📊 Forecast **final scores** and plan better learning content

---

## 🎯 Objectives

- ✅ Understand and apply **Bagging, Boosting, Voting and Stacking**
- ✅ Build models for both **classification** and **regression**
- ✅ Compare ensemble models with a **single base model**
- ✅ Evaluate models using proper **metrics and plots**
- ✅ Select the **best model** for each task
- ✅ Deploy the final models in a working **Streamlit app**

---

## 🗂️ Dataset Description

The dataset contains **1500 student records** with demographic indicators, engagement metrics and assessment scores. It is created inside the notebook using Python and saved as `student_data.csv`.

| Category | Feature | Description |
|---|---|---|
| 👤 Demographic | `age` | Age of the student |
| 👤 Demographic | `gender` | Male / Female |
| 👤 Demographic | `education_level` | School / Graduate / Postgraduate |
| 📚 Engagement | `time_spent_hours` | Total hours spent on the platform |
| 📚 Engagement | `sessions_count` | Number of learning sessions |
| 📚 Engagement | `quiz_attempts` | Number of quiz attempts |
| 📝 Assessment | `assignment_score` | Assignment marks (0 to 100) |
| 📝 Assessment | `quiz_score` | Quiz marks (0 to 100) |
| 📝 Assessment | `midterm_score` | Midterm marks (0 to 100) |
| 🎯 Target | `completion_status` | 0 = Not Completed, 1 = Completed |
| 🎯 Target | `final_score` | Final score (0 to 100) |

> ℹ️ **Note:** The dataset is synthetic (generated with Python) and a few missing values are added on purpose to show data preprocessing.

---

## 📁 Project Structure

```
smart_outcome_predictor/
│
├── 📓 smart_outcome_predictor.ipynb   # Main notebook (complete code)
├── 🌐 app.py                          # Streamlit web app
├── 📊 student_data.csv                # Dataset
├── 🤖 best_classifier.pkl             # Saved best classification model
├── 🤖 best_regressor.pkl              # Saved best regression model
├── ⚖️ scaler.pkl                      # Saved StandardScaler
├── 🏷️ feature_names.pkl               # Saved feature names
├── 📋 requirements.txt                # Required libraries
└── 📘 README.md                       # Project documentation
```

---

## 🛠️ Technologies Used

| Tool | Purpose |
|---|---|
| 🐍 Python | Programming language |
| 🐼 Pandas, NumPy | Data handling and calculations |
| 📊 Matplotlib, Seaborn | Data visualization |
| 🤖 Scikit-learn | Machine learning models and metrics |
| ⚡ XGBoost | Gradient boosting algorithm |
| 🌐 Streamlit | Web app deployment |
| 📓 Jupyter Notebook | Development environment |
| 💾 Joblib | Saving and loading models |

---

## 🔄 Project Workflow

| Part | Title | What We Did |
|---|---|---|
| **A** | 📚 Conceptual Foundation | Answered theory questions on ensemble learning |
| **B** | 🧪 Data Preparation | Created dataset, handled missing values, encoding, train-test split, scaling |
| **C** | 📦 Bagging | Bagging Classifier and Regressor vs single Decision Tree |
| **D** | ⚡ Boosting | AdaBoost, Gradient Boosting and XGBoost |
| **E** | 🗳️ Voting & Stacking | Hard/Soft Voting, Stacking Classifier and Regressor |
| **F** | 📊 Evaluation | Compared all models with tables and plots, selected the best model |
| **G** | 📝 Final Report | Written analysis, business interpretation and Streamlit app |

---

## 🤖 Models Implemented

### 🎯 Classification Models
- 🌳 Single Decision Tree (baseline)
- 📦 Bagging Classifier
- ⚡ AdaBoost Classifier
- 🔥 Gradient Boosting Classifier
- 🚀 XGBoost Classifier
- 🗳️ Voting Classifier (Hard and Soft)
- 🧱 Stacking Classifier

### 📈 Regression Models
- 🌳 Single Decision Tree (baseline)
- 📦 Bagging Regressor
- ⚡ AdaBoost Regressor
- 🔥 Gradient Boosting Regressor
- 🚀 XGBoost Regressor
- 🧱 Stacking Regressor

---

## 📏 Evaluation Metrics

| Task | Metrics Used |
|---|---|
| 🎯 Classification | Accuracy, Precision, Recall, F1-Score, ROC-AUC, Confusion Matrix |
| 📈 Regression | MAE, RMSE, R² Score |

---

## 🏆 Results

### 🎯 Classification Results

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---|---|---|---|---|
| Single Decision Tree | ____ | ____ | ____ | ____ | ____ |
| Bagging Classifier | ____ | ____ | ____ | ____ | ____ |
| AdaBoost Classifier | ____ | ____ | ____ | ____ | ____ |
| Gradient Boosting Classifier | ____ | ____ | ____ | ____ | ____ |
| XGBoost Classifier | ____ | ____ | ____ | ____ | ____ |
| Voting Classifier (Hard) | ____ | ____ | ____ | ____ | ____ |
| Voting Classifier (Soft) | ____ | ____ | ____ | ____ | ____ |
| Stacking Classifier | ____ | ____ | ____ | ____ | ____ |

### 📈 Regression Results

| Model | MAE | RMSE | R² Score |
|---|---|---|---|
| Single Decision Tree | ____ | ____ | ____ |
| Bagging Regressor | ____ | ____ | ____ |
| AdaBoost Regressor | ____ | ____ | ____ |
| Gradient Boosting Regressor | ____ | ____ | ____ |
| XGBoost Regressor | ____ | ____ | ____ |
| Stacking Regressor | ____ | ____ | ____ |

### 🥇 Best Models

| Task | Best Model | Main Score |
|---|---|---|
| 🎯 Classification | ____ | F1-Score = ____ |
| 📈 Regression | ____ | R² Score = ____ |

---

## 🌐 Streamlit App

The Streamlit app allows the user to enter student details and get instant predictions.

**Features:**
- 🎚️ Easy sliders and dropdowns for input
- ✅ Predicts whether the student will **complete the course**
- 📊 Shows the **completion probability**
- 🎯 Predicts the **final score** (0 to 100)

**📸 App Screenshot:**

![Streamlit App Screenshot](screenshots/app_screenshot.png)

> 💡 Create a folder named `screenshots` and add your app screenshot as `app_screenshot.png`.

---

## 🚀 How to Run

**1️⃣ Clone the repository**
```bash
git clone https://github.com/your-username/smart-outcome-predictor.git
cd smart-outcome-predictor
```

**2️⃣ Install required libraries**
```bash
pip install -r requirements.txt
```

**3️⃣ Run the Jupyter Notebook**

Open `smart_outcome_predictor.ipynb` and run all cells from top to bottom. This will create the dataset and save the model files.

**4️⃣ Run the Streamlit app**
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501` 🎉

---

## 🎥 Video Explanation

📺 **Watch the complete project explanation here:**

👉 [Click here to watch the video]https://drive.google.com/file/d/16L-XEZsDag1zOl9i2ylvqfxuKm2c8Huy/view?usp=sharing

---

## 🧠 Key Learnings

- 📦 **Bagging** reduces variance and makes unstable models stable
- ⚡ **Boosting** reduces bias by learning from previous mistakes
- 🗳️ **Voting** combines different models, and soft voting uses probabilities
- 🧱 **Stacking** uses a meta-learner to combine models in the best way
- ⚖️ Ensemble models perform better than a single model
- 🔑 Engagement features (time spent, sessions, scores) are the most important for prediction

---

## 💼 Business Impact

- 🆘 Identify students who are **likely to drop out** and support them early
- 📊 Forecast final scores to **plan better content and classes**
- 📈 Motivate students to stay active, because **engagement matters most**
- ✅ Make reliable decisions using stable ensemble predictions

---

## 🔮 Future Improvements

- 🔧 Hyperparameter tuning using GridSearchCV or RandomizedSearchCV
- 📂 Use real student data from an online learning platform
- 🧩 Add more features like video watch time and discussion activity
- ☁️ Deploy the app online using Streamlit Cloud

---

⭐ If you like this project, please give it a star on GitHub! ⭐