FENIX DIGITAL FAQ Chatbot

An intelligent FAQ chatbot built with Python, Flask, and Machine Learning. The application provides a web-based chat interface for answering common customer questions about products, services, accounts, payments, returns, technical support, data security, careers, and company information.

The chatbot combines TF-IDF text vectorization, Multinomial Naive Bayes classification, keyword matching, string similarity, alternative phrasings, and conversation context to make FAQ matching more flexible and interactive.

Note: This README is based on the provided Python application (script.py). The project currently contains company/demo information such as FENIX DIGITAL, example contact details, and placeholder URLs that should be replaced before production use.

✨ Features

🤖 Machine-learning-based FAQ classification

💬 Natural-language question matching

🔎 TF-IDF + Multinomial Naive Bayes model

🧠 Conversation context and follow-up question handling

🔁 Alternative phrasings for common questions

🏷️ Keyword-based fallback matching

📊 String similarity matching using SequenceMatcher

👋 Greeting and farewell detection

🙏 Thanks/acknowledgement responses

📋 Interactive FAQ menu

⚡ Quick-action API endpoints

🌐 Flask web interface

💾 Trained model persistence using Joblib

🎲 Multiple randomized responses for greetings, farewells, and fallback messages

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

Matching strategy

The application attempts to understand a user's question using several techniques:

Follow-up detection

Checks whether the user is continuing the previous topic.

Supports phrases such as "tell me more", "explain", "details", and "what about".

Special commands

The menu command displays available FAQ categories.

Machine-learning prediction

Uses a trained text-classification pipeline.

A prediction is accepted when its probability exceeds the configured 0.3 confidence threshold.

Exact matching

Checks whether the cleaned input directly matches a known FAQ question.

Alternative phrasing matching

Maps different ways of asking the same question to a canonical FAQ question.

Keyword + similarity matching

Scores keyword matches.

Adds a weighted SequenceMatcher similarity score.

Returns a match only when the final score reaches the configured threshold.

Fallback response

If no sufficiently strong match is found, the chatbot asks the user to rephrase the question.

🧠 Machine Learning Model

The chatbot trains a text-classification model using the FAQ questions, their keywords, and alternative phrasings.

Pipeline

Training Text
     │
     ▼
TF-IDF Vectorizer
     │
     │  n-grams: 1 to 2
     │  max_features: 5000
     ▼
Multinomial Naive Bayes
     │
     ▼
FAQ Question Classifier

The implementation uses:

TfidfVectorizer(ngram_range=(1, 2), max_features=5000)

MultinomialNB()

make_pipeline()

The trained pipeline is saved as:

chatbot_model_final.joblib

On startup, the application attempts to load the saved model. If the model is unavailable, it automatically trains a new model.

📚 Supported FAQ Categories

The current chatbot includes questions covering:

Products & Services

Products offered

Services provided

Software solutions

Product selection

Free trial

Testing the service

Account & Login

Forgot password

Password reset

Account access

Billing & Payments

Accepted payment methods

Returns & Refunds

Return policy

Refund timing

Initiating a return

Company Information

Company name

Company location

Customer support availability

Customer service contact information

Technical Support

User guides and documentation

Technical assistance

Troubleshooting

Data Security

Data security

Encryption

Privacy and compliance

Careers & Hiring

Job applications

Interview process

Hiring stages

🗂️ Project Structure

A suitable project structure for the application is:

fenix-digital-faq-chatbot/
│
├── script.py
├── chatbot_model_final.joblib
├── requirements.txt
├── README.md
│
└── templates/
    └── chat.html

File descriptions

File

Purpose

script.py

Main Flask application, chatbot logic, FAQ data, ML training, and API routes

chatbot_model_final.joblib

Persisted machine-learning model generated by the application

templates/chat.html

Flask HTML chat interface required by the / route

requirements.txt

Python dependencies required to run the application

README.md

Project documentation

chat.html is referenced by the Python application but was not included in the provided Python file. You will need the corresponding template for the web interface to render successfully.

⚙️ Technologies Used

Python 3

Flask — web application and REST-style endpoints

Scikit-learn — machine-learning pipeline

TF-IDF — text feature extraction

Multinomial Naive Bayes — FAQ classification

Joblib — model serialization

Regex (re) — text preprocessing

difflib / SequenceMatcher — text similarity

JSON — request/response handling

HTML/Jinja templates — web interface

🚀 Getting Started

1. Clone the repository

git clone https://github.com/<your-username>/fenix-digital-faq-chatbot.git
cd fenix-digital-faq-chatbot

Replace <your-username> and the repository name with your actual GitHub details.

2. Create a virtual environment

Windows

python -m venv venv
venv\Scripts\activate

macOS / Linux

python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install flask scikit-learn joblib

Or, if a requirements.txt file is included:

pip install -r requirements.txt

4. Make sure the Flask template exists

The application uses:

render_template('chat.html')

Therefore, create:

templates/chat.html

and place the chatbot frontend there.

5. Run the application

python script.py

The application starts Flask using:

app.run(debug=True)

Open the local application in your browser at the address shown by Flask, normally:

http://127.0.0.1:5000/

🔌 Application Endpoints

GET /

Loads the chatbot web interface.

GET /

The endpoint renders:

templates/chat.html

POST /send_message

Processes a user's chatbot message.

Request

{
  "message": "What products do you offer?"
}

Response

{
  "response": "We offer awesome software solutions! ..."
}

POST /quick_action

Processes predefined quick actions.

Supported actions include:

Products
Support
Billing
Account
Menu

Example request

{
  "action": "Products"
}

Example response

{
  "user_message": "What products do you offer?",
  "response": "We offer awesome software solutions! ..."
}

💬 Example Conversations

Product question

User: What kind of software do you have?

Bot: We offer awesome software solutions! 🚀
     You can choose from our Enterprise CRM,
     Project Management Suite, or Data Analytics tools.

Alternative phrasing

User: I want to return something

Bot: Log into your account, go to 'Order History',
     select the item you wish to return, and click 'Return Item'.

Follow-up conversation

User: What products do you offer?

Bot: We offer awesome software solutions...

User: Tell me more about CRM

Bot: Our Enterprise CRM helps you...

Unknown question

User: What is the meaning of quantum computing?

Bot: I want to make sure I understand correctly.
     Could you rephrase that?

🧩 Adding New FAQs

New FAQ entries can be added to the qa_pairs dictionary in script.py.

A typical FAQ follows this structure:

"your question": {
    "answer": "Your answer here.",
    "keywords": [
        "keyword1",
        "keyword2",
        "keyword3"
    ]
}

For FAQs that support contextual follow-up questions, a follow_ups dictionary can also be added:

"main question": {
    "answer": "Main answer.",
    "keywords": ["keyword1", "keyword2"],
    "follow_ups": {
        "topic1": "Detailed response about topic 1.",
        "topic2": "Detailed response about topic 2."
    }
}

Adding alternative phrasings

Alternative ways of asking an existing FAQ can be registered in:

alternative_phrasings = {
    "another way to ask the question": "main question"
}

This allows users to ask the same question using different wording.

🔄 Retraining the Model

The chatbot constructor supports a retrain parameter:

SmartChatbot(retrain=False)

When retrain=True, the model is trained from the current FAQ data and saved to the configured model path.

Example:

chatbot = SmartChatbot(retrain=True)

This is useful after adding or substantially modifying FAQ questions, keywords, or alternative phrasings.

🔐 Production Considerations

The current code is suitable as a learning/demo project, but several changes should be made before deploying it publicly.

1. Change the Flask secret key

The application currently contains:

app.secret_key = 'your-secret-key-here'

Use a secure environment variable instead of keeping a secret directly in source code.

2. Disable debug mode

The application currently runs with:

app.run(debug=True)

Debug mode should not be enabled in production.

3. Replace demo company information

The FAQ dataset contains example/demo information including:

FENIX DIGITAL

Example addresses

Example phone numbers

Example email addresses

Example help-center URLs

Example company URLs

Replace these with verified production information.

4. Improve error handling

The current model-loading code uses a broad exception handler. Production applications should catch expected exceptions explicitly and log failures appropriately.

5. Move FAQ data outside the Python source

For a larger application, consider storing FAQ content in:

JSON

YAML

CSV

SQLite/PostgreSQL

A dedicated knowledge base

This makes content updates easier without modifying application logic.

📈 Possible Future Improvements

This project can be extended into a more advanced customer-support chatbot.

Natural Language Improvements

Sentence embeddings

Semantic similarity

Transformer-based models

Intent classification

Entity extraction

Better contextual understanding

Conversation Improvements

Persistent conversation history

User-specific sessions

Multi-turn conversations

Context-aware follow-up questions

Conversation summaries

Backend Improvements

Database-backed FAQ management

Admin dashboard

Authentication

Conversation logging

Analytics dashboard

Feedback collection

Deployment Improvements

Environment-based configuration

Production WSGI server

Docker support

Cloud deployment

CI/CD pipeline

Automated testing

🧪 Testing Checklist

Before publishing the project, test:

Greeting messages

Farewell messages

FAQ exact matches

Alternative phrasings

Keyword-based questions

Follow-up questions

Unknown questions

Menu command

Quick actions

Model loading

Model retraining

Flask endpoints

Invalid/missing JSON input

Frontend rendering

🎯 Learning Outcomes

This project demonstrates how several concepts can be combined into a practical Python application:

Natural Language Processing fundamentals

Text preprocessing

TF-IDF feature extraction

Supervised machine learning

Naive Bayes classification

Confidence-based prediction

String similarity

Rule-based matching

Conversational context

Flask web development

REST-style API endpoints

Model persistence

Frontend/backend integration

📌 Project Status

Current status: Functional prototype / learning project

The provided Python implementation contains the core chatbot engine and Flask backend. A complete GitHub deployment should additionally include the frontend template, dependency file, and any generated model file required by the chosen repository workflow.

🤝 Contributing

Contributions are welcome.

A typical contribution workflow:

git checkout -b feature/your-feature

Make your changes, test them, and commit:

git add .
git commit -m "Add new FAQ feature"
git push origin feature/your-feature

Then open a Pull Request on GitHub.
