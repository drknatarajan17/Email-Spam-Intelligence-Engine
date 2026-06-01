# 📧 AI-Powered Email Security & Spam Intelligence Dashboard

## 🎯 Overview

The AI-Powered Email Security & Spam Intelligence Dashboard is a Machine Learning and Natural Language Processing (NLP) based application that automatically detects spam emails and provides email security analytics.

The system analyzes email content, classifies emails as **Spam** or **Safe (Ham)**, and generates interactive analytics dashboards for email traffic monitoring.

This project demonstrates the practical application of NLP, Machine Learning, and Data Analytics in cybersecurity and email filtering systems.

---

## 🚀 Features

### 🔍 Single Email Analysis

* Detect Spam Emails
* Detect Safe (Ham) Emails
* Confidence Score Prediction
* Risk Indicator

### 📂 Bulk Email Processing

* Upload CSV Files
* Analyze Multiple Emails
* Automatic Classification
* Download Prediction Results

### 📊 Analytics Dashboard

* Total Emails Processed
* Spam Email Count
* Safe Email Count
* Spam Rate Percentage
* Pie Chart Visualization
* Bar Chart Visualization

### 📈 Reporting

* Download Prediction Reports
* CSV Export Support

---

## 🧠 Machine Learning Workflow

Email Text
↓
Text Preprocessing
↓
TF-IDF Vectorization
↓
Multinomial Naive Bayes
↓
Spam / Ham Prediction
↓
Analytics Dashboard

---

## 🛠 Technologies Used

| Technology              | Purpose                  |
| ----------------------- | ------------------------ |
| Python                  | Programming Language     |
| Pandas                  | Data Processing          |
| Scikit-Learn            | Machine Learning         |
| TF-IDF                  | Text Vectorization       |
| Multinomial Naive Bayes | Classification Algorithm |
| Streamlit               | Web Dashboard            |
| Matplotlib              | Data Visualization       |

---

## 📂 Project Structure

```text
AI-Email-Security-Dashboard
│
├── spam_app.py
├── train_spam_model.py
├── spam_dataset.csv
├── spam_model.pkl
├── spam_vectorizer.pkl
├── requirements.txt
├── README.md
└── LICENSE
```

---

## 📊 Dataset Format

```csv
email_text,label
Congratulations! You won a lottery,Spam
Claim your free gift card now,Spam
Meeting scheduled tomorrow,Ham
Please find attached report,Ham
```

---

## ▶️ How to Run

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Train Model

```bash
python train_spam_model.py
```

### Step 3: Run Dashboard

```bash
streamlit run spam_app.py
```

---

## 📸 Dashboard Modules

### 🏠 Home

* Single Email Detection
* Confidence Score
* Risk Assessment

### 📂 Bulk Upload

* CSV Upload
* Multi-Email Analysis
* Download Results

### 📈 Analytics

* Spam Rate Calculation
* Pie Charts
* Bar Graphs
* Email Statistics

### 📖 About

* Project Details
* Technologies
* Workflow
* Future Scope

---

## 🎓 Learning Outcomes

* Natural Language Processing (NLP)
* TF-IDF Vectorization
* Text Classification
* Machine Learning Model Training
* Dashboard Development
* Data Analytics
* Cybersecurity Applications

---

## 🔮 Future Enhancements

* Phishing Email Detection
* URL Threat Analysis
* Deep Learning Models (BERT)
* Real-Time Email Monitoring
* Email Threat Intelligence
* Cloud Deployment
* User Authentication

---

## 👨‍💻 Author

**Dr. K. Natarajan**
BOSCH Global Software Technologies
Hyderabad

---

## ⭐ Project Highlights

✅ NLP-Based Email Classification
✅ Machine Learning Powered Detection
✅ Interactive Analytics Dashboard
✅ Bulk Email Processing
✅ Streamlit Web Application
✅ GitHub Portfolio Project
