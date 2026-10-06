# 📊 WhatsApp Chat Analyzer

A **WhatsApp Chat Analysis Web Application** built using **Python and Streamlit** that analyzes exported WhatsApp conversations and provides meaningful insights through statistics and interactive visualizations.

The application processes WhatsApp chat data to identify messaging patterns, user activity, frequently used words, emojis, and other conversation-level statistics.

## 🚀 Features

- 📈 **Overall Statistics**
  - Total messages
  - Total words
  - Media shared
  - Links shared
  - Total participants

- 👤 **User-wise Analysis**
  - Analyze activity of individual participants
  - Compare message contributions between users

- 📅 **Timeline Analysis**
  - Monthly message activity
  - Daily message activity
  - Identify periods with higher/lower chat activity

- 🔤 **Most Common Words**
  - Identify frequently used words
  - Generate word-frequency insights

- 😀 **Emoji Analysis**
  - Extract emojis used in conversations
  - Display the most frequently used emojis

- 📊 **Interactive Visualizations**
  - Graphs and charts using Matplotlib and Plotly
  - Easy-to-understand representation of chat patterns

## 🛠️ Tech Stack

- **Python**
- **Streamlit** – Web application framework
- **Pandas** – Data processing and analysis
- **Matplotlib** – Data visualization
- **Plotly** – Interactive visualizations
- **Scikit-learn** – Data processing/analysis utilities
- **Emoji** – Emoji extraction and analysis
- **URLExtract** – URL detection and analysis

## 📂 Project Structure

```text
WhatsApp-Chat-Analyzer/
│
├── app.py
├── preprocessor.py
├── helper.py
├── requirements.txt
└── README.md
```

> The exact project structure may vary depending on the version of the project.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/whatsapp-chat-analyzer.git
cd whatsapp-chat-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📱 How to Use

1. Open WhatsApp.
2. Export the chat you want to analyze **without media**.
3. Upload the exported `.txt` chat file to the application.
4. Select the participant you want to analyze, or choose overall analysis.
5. Explore the generated statistics and visualizations.

## 📊 Example Insights

The analyzer can help answer questions such as:

- Who sends the most messages?
- Which month had the highest chat activity?
- What are the most frequently used words?
- Which emojis are used most often?
- How many links were shared?
- How active is each participant?
- What are the overall messaging patterns?

## 🎯 Project Objective

The main objective of this project is to transform raw WhatsApp chat data into **useful and understandable insights** using data preprocessing, exploratory data analysis, and visualization techniques.

Instead of manually going through thousands of messages, users can upload their chat export and quickly understand their conversation patterns.

## 🔮 Future Improvements

- Sentiment analysis of conversations
- AI-powered conversation summaries
- Toxicity and emotion detection
- Chat activity prediction
- Improved multilingual support
- AI-generated insights from conversations
- Export analysis reports as PDF
- Support for additional chat platforms



## ⭐ If You Like This Project

If you find this project useful, consider giving the repository a ⭐ on GitHub.
