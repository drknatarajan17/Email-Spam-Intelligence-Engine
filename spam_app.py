import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Email Security Dashboard",
    page_icon="📧",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("spam_vectorizer.pkl", "rb"))

# ---------------- HEADER ----------------
st.markdown("""
<h1 style='text-align:center;color:#1f77b4;'>
📧 AI-Powered Email Security & Spam Intelligence Dashboard
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<h4 style='text-align:center;color:gray;'>
Spam Detection using NLP, TF-IDF and Machine Learning
</h4>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 Navigation")

menu = st.sidebar.radio(
    "Select Option",
    [
        "🏠 Home",
        "📂 Bulk Upload",
        "📈 Analytics",
        "📖 About"
    ]
)

# ==================================================
# HOME
# ==================================================
if menu == "🏠 Home":

    st.subheader("🔍 Email Scanner")

    email_text = st.text_area(
        "Enter Email Content",
        height=200,
        placeholder="Congratulations! You won ₹50,000."
    )

    if st.button("🚀 Analyze Email"):

        if email_text.strip() == "":
            st.warning("Please enter email content")

        else:

            email_vector = vectorizer.transform([email_text])

            prediction = model.predict(email_vector)[0]

            probability = model.predict_proba(email_vector)

            spam_prob = round(max(probability[0]) * 100, 2)

            st.markdown("## 📌 Detection Results")

            col1, col2 = st.columns(2)

            with col1:

                if prediction == "Spam":

                    st.error("🚨 SPAM EMAIL DETECTED")

                else:

                    st.success("✅ SAFE EMAIL")

            with col2:

                st.info(
                    f"📊 Confidence Score: {spam_prob}%"
                )

            st.progress(int(spam_prob))

# ==================================================
# BULK UPLOAD
# ==================================================
elif menu == "📂 Bulk Upload":

    st.header("📂 Bulk Email Analysis")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)

        df.columns = df.columns.str.strip().str.lower()

        if "email_text" not in df.columns:

            st.error(
                "CSV must contain 'email_text' column"
            )

        else:

            email_vectors = vectorizer.transform(
                df["email_text"]
            )

            predictions = model.predict(email_vectors)

            df["Prediction"] = predictions

            st.subheader("✅ Results")

            st.dataframe(df)

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Results",
                data=csv,
                file_name="spam_predictions.csv",
                mime="text/csv"
            )

# ==================================================
# ANALYTICS
# ==================================================
elif menu == "📈 Analytics":

    st.header("📈 Spam Analytics Dashboard")

    uploaded_file = st.file_uploader(
        "Upload CSV for Analytics",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)

        df.columns = df.columns.str.strip().str.lower()

        if "email_text" not in df.columns:

            st.error(
                "CSV must contain 'email_text' column"
            )

        else:

            email_vectors = vectorizer.transform(
                df["email_text"]
            )

            predictions = model.predict(email_vectors)

            df["Prediction"] = predictions

            spam_count = (
                df["Prediction"] == "Spam"
            ).sum()

            ham_count = (
                df["Prediction"] == "Ham"
            ).sum()

            total = len(df)

            spam_rate = round(
                (spam_count / total) * 100,
                2
            )

            # Metrics
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "📧 Total Emails",
                    total
                )

            with col2:
                st.metric(
                    "🚨 Spam Emails",
                    spam_count
                )

            with col3:
                st.metric(
                    "✅ Safe Emails",
                    ham_count
                )

            with col4:
                st.metric(
                    "📊 Spam Rate %",
                    spam_rate
                )

            # Pie Chart
            st.subheader(
                "🥧 Spam vs Safe Distribution"
            )

            fig1, ax1 = plt.subplots()

            ax1.pie(
                [spam_count, ham_count],
                labels=["Spam", "Safe"],
                autopct="%1.1f%%"
            )

            st.pyplot(fig1)

            # Bar Chart
            st.subheader(
                "📊 Email Category Count"
            )

            fig2, ax2 = plt.subplots()

            ax2.bar(
                ["Spam", "Safe"],
                [spam_count, ham_count]
            )

            ax2.set_ylabel("Count")

            st.pyplot(fig2)

# ==================================================
# ABOUT
# ==================================================
elif menu == "📖 About":

    st.header(
        "📖 About AI Email Security Dashboard"
    )

    st.markdown("""
### 🎯 Project Overview

AI-powered email security system that
automatically detects spam emails using
Natural Language Processing and Machine Learning.

---

### 🚀 Objectives

- Detect spam emails
- Improve email security
- Reduce manual filtering
- Analyze bulk email traffic

---

### 🛠 Technologies Used

- Python
- NLP
- TF-IDF
- Naive Bayes
- Streamlit
- Pandas
- Matplotlib

---

### ⚙ Workflow

Email Text
↓
TF-IDF Vectorization
↓
Naive Bayes Classifier
↓
Spam / Safe Prediction
↓
Analytics Dashboard

---

### 🔮 Future Enhancements

- Phishing Detection
- URL Risk Analysis
- Deep Learning (BERT)
- Real-Time Monitoring
- Email Threat Intelligence
""")
