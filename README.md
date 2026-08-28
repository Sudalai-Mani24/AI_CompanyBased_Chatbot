
# 🤖 FENIX DIGITAL FAQ Chatbot

A smart FAQ chatbot built with **Python, Flask, and Machine Learning** to answer common customer questions through a web-based chat interface.

## 🚀 Features

- 🤖 FAQ classification using Machine Learning
- 🧠 TF-IDF + Multinomial Naive Bayes
- 💬 Natural-language question matching
- 🔁 Alternative question phrasing support
- 🧩 Keyword and similarity-based matching
- 🗣️ Follow-up conversation handling
- 👋 Greeting and farewell responses
- 📋 Interactive FAQ menu
- 🌐 Flask web interface
- 💾 Model saving with Joblib

## 🛠️ Technologies

- Python
- Flask
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Joblib

🏗️ How It Works

The chatbot follows a multi-stage response pipeline:

                   User Message
                        │
                        ▼
              Text Preprocessing
                        │
                        ▼
             Follow-up Detection
                        │
                ┌───────┴────────┐
                │                │
             Follow-up?        No
                │                │
                ▼                ▼
        Context-based       Special Command
           Response              │
                                 ▼
                         FAQ Matching Engine
                                 │
             ┌───────────────────┼───────────────────┐
             ▼                   ▼                   ▼
        ML Prediction       Exact Match        Alternative
                                                Phrasing
             │                   │                   │
             └───────────────────┼───────────────────┘
                                 ▼
                       Keyword + Similarity
                              Matching
                                 │
                                 ▼
                       Best Matching FAQ
                                 │
                                 ▼
                           Final Response



The chatbot uses **TF-IDF** to convert text into numerical features and **Multinomial Naive Bayes** to identify the most relevant FAQ.

## 📂 Project Structure

FENIX-DIGITAL-FAQ-CHATBOT/
│
├── script.py
├── chatbot_model_final.joblib
├── requirements.txt
├── README.md
│
└── templates/
    └── chat.html
```

▶️ Run Locally

 1. Clone the repository

bash
git clone https://github.com/<your-username>/FENIX-DIGITAL-FAQ-CHATBOT.git
cd FENIX-DIGITAL-FAQ-CHATBOT
---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application


python script.py
```

Open:


http://127.0.0.1:5000/
```

## 💬 Example


User: What products do you offer?

Bot: We offer awesome software solutions!
    CRM, Project Management, and Data Analytics tools.
```

The chatbot also understands variations such as:


"What kind of software do you have?"
"Do you provide software solutions?"
"What solutions do you provide?"

🎯 Learning Outcomes

This project demonstrates:

* Python application development
* NLP fundamentals
* Text classification
* Machine Learning
* Flask web development
* API handling
* Conversational context

👨‍💻 Author

Sudalai Mani S | Computer Science Engineering Graduate | AI enthusiast

⭐ If you found this project useful, consider giving it a star!


