#!/usr/bin/env python3
"""
CompanyName FAQ Chatbot - Flask Web Interface
"""

from flask import Flask, render_template, request, jsonify, session
import re
import random
import time
import json
import joblib
from difflib import SequenceMatcher
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
import threading

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this for production

class SmartChatbot:
    def __init__(self, model_path="chatbot_model_final.joblib", retrain=False):
        self.model_path = model_path
        
        # Initialize all attributes first
        self.qa_pairs = {}
        self.alternative_phrasings = {}
        self.greetings = []
        self.farewells = []
        self.responses = {}
        self.conversation_context = {}
        
        # Now load the data
        self.load_data()
        
        # NEW: Model training and loading
        if retrain:
            self.train_model()
        else:
            try:
                self.model = joblib.load(model_path)
                print("Model loaded successfully!")
            except:
                print("No model found. Training a new one...")
                self.train_model()
    
    def load_data(self):
        """Load all chatbot data including QA pairs, alternative phrasings, etc."""
        # Enhanced greetings and interactive elements
        self.greetings = ["hello", "hi", "hey", "greetings", "good morning", "good afternoon", "good evening", "howdy", "yo", "what's up"]
        self.farewells = ["bye", "goodbye", "see you", "farewell", "quit", "exit", "stop", "end", "later", "cya", "adios"]

        self.responses = {
            "greeting": [
                "Hey there! 👋 Welcome to CompanyName! How can I make your day better?",
                "Hello! 😊 Great to see you! What can I help you with today?",
                "Hi there! 🎉 Welcome to the best support chatbot around! What's on your mind?",
                "Greetings! 🚀 Ready to help you with anything you need!"
            ],
            "farewell": [
                "Thanks for chatting! 😊 Have an amazing day!",
                "Goodbye! 👋 Remember, I'm always here if you need me!",
                "See you later! 🚀 Don't hesitate to come back with more questions!",
                "Take care! 😊 Looking forward to our next chat!"
            ],
            "default": [
                "I want to make sure I understand correctly. Could you rephrase that? 🤔",
                "I'm not sure I caught that. Could you try asking differently? 💭",
                "Let me make sure I help you properly. Could you ask that in another way? 🎯",
                "I'm still learning! Could you phrase that differently? 😊"
            ],
            "thanks": [
                "You're very welcome! 😊 Is there anything else I can help with?",
                "Happy to help! 🎉 What else can I do for you today?",
                "Anytime! 😄 I'm here whenever you need assistance!",
                "Glad I could help! 🚀 What else would you like to know?"
            ]
        }

        # NEW: Conversation state tracking
        self.conversation_context = {
            "last_topic": None,
            "last_question": None,
            "follow_up_expected": False
        }
        
        # Enhanced alternative phrasings mapping
        self.alternative_phrasings = {
            # Products & Services variations
            "does the company provide software solutions": "do you provide software solutions",
            "do you have software solutions": "do you provide software solutions",
            "are you providing software": "do you provide software solutions",
            "what software do you offer": "what products do you offer",
            "what kind of software do you have": "what products do you offer",
            "what solutions do you provide": "what services do you provide",
            "what kind of services do you offer": "what services do you provide",
            "what do you sell": "what products do you offer",
            "what can I buy from you": "what products do you offer",
            "what are your offerings": "what products do you offer",

            # Returns & Refunds
            "how to return something": "how do I initiate a return",
            "want to return an item": "how do I initiate a return",
            "refund process": "how do I initiate a return",
            "how do I get a refund": "how do I initiate a return",

            # Documentation
            "where are the manuals": "where can I find user guides",
            "need documentation": "where can I find user guides",
            "help guides": "where can I find user guides",
            "user documentation": "where can I find user guides",

            # Technical Help
            "having technical problems": "i need technical help",
            "product is broken": "i need technical help",
            "need tech support": "i need technical help",
            "technical assistance": "i need technical help",

            # Data Security
            "is my information protected": "is my data secure",
            "how secure is my data": "is my data secure",
            "data privacy": "is my data secure",
            "security features": "is my data secure",

            # Careers
            "job openings": "how can I apply for a job",
            "career opportunities": "how can I apply for a job",
            "working at company": "how can I apply for a job",
            "job application process": "how can I apply for a job",

            # Interview Process
            "whats the hiring process": "what is your interview process",
            "interview stages": "what is your interview process",
            "recruitment steps": "what is your interview process",
            "job interview process": "what is your interview process",
            
            # Free trial variations
            "can I try your service": "do you offer a free trial",
            "is there a free version": "do you offer a free trial",
            "can I test your product": "do you offer a free trial",
            "how to test your service": "how can I test your service",
            "want to try your service": "how can I test your service",
            "demo version available": "do you offer a free trial",
            "free sample": "do you offer a free trial",
            
            # Location variations
            "where are you located": "where is your company located",
            "whats your address": "where is your company located",
            "where is your office": "where is your company located",
            "where can I find you": "where is your company located",
            "what is your physical location": "where is your company located",
            
            # Payment variations
            "how can I pay": "what payment methods do you accept",
            "what cards do you take": "what payment methods do you accept",
            "do you accept paypal": "what payment methods do you accept",
            "payment options": "what payment methods do you accept",
            "how do you accept payment": "what payment methods do you accept",
            
            # Password variations
            "forgot password": "i forgot my password how do I reset it",
            "cant remember password": "i forgot my password how do I reset it",
            "password reset": "i forgot my password how do I reset it",
            "locked out of account": "i forgot my password how do I reset it",
            "can't login": "i forgot my password how do I reset it",
            
            # Product selection variations
            "which product should I choose": "how do I choose the right product service for my needs",
            "need help selecting": "how do I choose the right product service for my needs",
            "what's right for me": "how do I choose the right product service for my needs"
        }

        # Load QA data
        self.qa_pairs = {
            # ===== PRODUCTS & SERVICES =====
            "what products do you offer": {
                "answer": "We offer awesome software solutions! 🚀 You can choose from our Enterprise CRM, Project Management Suite, or Data Analytics tools. Want me to tell you more about any specific product?",
                "keywords": ["products", "offer", "sell", "provide", "have", "software", "solutions", "tools", "what kind of", "what types of", "available", "catalog", "inventory"],
                "follow_ups": {
                    "crm": "Our Enterprise CRM helps you:\n• Gain a 360° view of every customer by centralizing data and interactions\n• Boost sales efficiency with real-time lead tracking and pipeline management\n• Automate marketing campaigns with personalized outreach to nurture leads\n• Make data-driven decisions through advanced reporting and forecasting tools\n• Scale easily, whether you’re a startup or a large enterprise\n• Integrate seamlessly with email, ERP, and other business tools\nPerfect for businesses that want stronger customer relationships, faster deal closures, and improved retention\n✅ Ideal for businesses that want to strengthen relationships, shorten sales cycles, and improve customer retention.",
                    "project management": "Our Project Management Suite enables you to:\n• Track tasks and workflows to ensure nothing is missed\n• Collaborate with your team in one centralized hub with file sharing and discussions\n• Optimize resources and balance workloads effectively\n• Visualize timelines and milestones with Gantt charts and drag-and-drop tools\n• Adapt to Agile, Scrum, or Waterfall project styles with ease\n• Access real-time reports on project status, budgets, and risks\nPerfect for teams that want to deliver projects on time, improve productivity, and stay aligned without chaos\n✅ Perfect for teams that want to deliver projects on time, improve productivity, and stay aligned without chaos.",
                    "data analytics": "Our Data Analytics Platform empowers you to:\n• Collect, clean, and unify data from multiple sources into one dashboard\n• Uncover actionable insights with interactive reports and visualizations\n• Track KPIs in real time to measure business performance\n• Use predictive analytics to forecast trends and customer behavior\n• Empower teams with self-service analytics, no coding required\n• Ensure security and compliance with enterprise-grade governance\nPerfect for companies that want to turn raw data into smarter decisions, faster growth, and a competitive edge\n✅ Perfect for organizations that want to turn raw data into a competitive advantage, drive smarter decisions, and maximize ROI.",
                    
                }
             },
             "what services do you provide": {
                "answer": "We provide complete business solutions! 💼 This includes software implementation, cloud migration, data analytics consulting, and ongoing technical support to make sure you succeed.",
                "keywords": ["services", "provide", "offer", "consulting", "support", "implementation", "migration", "help", "assistance", "what can you do", "capabilities"]
            },
            "do you provide software solutions": {
                "answer": "Absolutely! 🎯 We specialize in:\n\n✓ CRM systems\n✓ Project management tools\n✓ Data analytics platforms\n✓ Custom software development\n\nWe provide both the software and ongoing support!",
                "keywords": ["software solutions", "provide software", "offer software", "software services", "solutions"]
            },
            "how do I choose the right product service for my needs": {
                "answer": "Great question! 🤔 I recommend starting with our Product Selector Tool on our website - it's super helpful! Or I can connect you with our sales team for personalized advice. Which would you prefer?",
                "keywords": ["choose", "right product", "which product", "what should I get", "needs", "selection", "decision", "pick", "select", "recommendation", "advice", "guidance", "what's best", "suitable"]
            },
            "do you offer a free trial": {
                "answer": "Absolutely! 🎉 You can test our service with a 14-day free trial of our Premium plan! You'll get full access to all features, and no credit card is required. Ready to get started?",
                "keywords": ["free trial", "test", "try", "demo", "trial period", "free version", "sample", "evaluation", "test drive", "no cost", "free access", "temporary access"]
            },
            "how can I test your service": {
                "answer": "You can test our service right now with our 14-day free trial! 🚀 It gives you full access to all features without any commitment. Would you like me to send you the sign-up link?",
                "keywords": ["test", "try out", "demo", "experiment", "check out", "evaluate", "sample", "see how it works", "get a feel", "experience", "hands-on"]
            },

            # ===== ACCOUNT & LOGIN SUPPORT =====
            "i forgot my password how do I reset it": {
                "answer": "No worries! 🔑 Just click 'Forgot Password' on our login page, enter your email, and we'll send you a secure reset link right away. Check your spam folder if you don't see it within 5 minutes!",
                "keywords": ["password", "forgot", "reset", "login", "access", "account recovery", "locked out", "can't log in", "sign in problem", "authentication", "security", "recover account"]
            },
            
            # ===== BILLING & PAYMENTS =====
            "what payment methods do you accept": {
               "answer": "We accept all major payment options! 💳\n\n→ Visa, MasterCard, Amex\n→ PayPal, Apple Pay\n→ Bank transfers\n→ Wire transfers (for annual plans)\n\nWhat payment method works best for you?",
               "keywords": ["payment", "pay", "credit card", "paypal", "methods", "accept", "payment options"]
            },

            # ===== RETURNS & REFUNDS =====
            "do you have return policy": {
                "answer": "We offer a 30-day money-back guarantee on all products and services. Physical products must be in original condition with all packaging. Software and digital products must be deactivated. Services must be canceled before completion. See our Returns Policy page for full details and exceptions.", 
                "keywords": ["return","Return","return policy","Return Policy","RETURN POLICY","refunds","Refunds","REFUNDS"]   
            },
            "do you provide refund timing": {
                "answer": "Once we receive your returned item, refund processing takes 3-5 business days. The time for the refund to appear on your statement depends on your financial institution: credit cards (5-10 business days), PayPal (2-3 business days), bank transfers (7-14 business days). You'll receive email confirmation at each step.",
                "keywords": ["refund","Refund","REFUND","refund time","Refund Time","REFUND TIMING","REFUND TIME"]
            },

           # ===== COMPANY INFORMATION =====
            "what is your company's name": {
                "answer": "Our company's name is FENIX DIGITAL",
                "keywords": ["name","company's name","COMPANY'S NAME","identity"],
            
            },
            "where is your company located": {
                "answer": "Our headquarters is in vibrant New York City! 🗽 Specifically at 123 Business Avenue, Suite 100. We also have offices in San Francisco, London, and Singapore. Where are you located?",
                "keywords": ["location", "address", "office", "headquarters", "where", "based", "located", "physical location", "visit", "come to", "find you", "your place", "head office"]
            },
            "how can i get the customer support": {
                "answer": "Our customer support team is available between Monday-Friday 9:00 AM to 6:00 PM EST, excluding major holidays. Live chat and phone support are available during these hours. Email support (support@company.com) is monitored 24/7 with responses within 4 business hours.",
                "keywords": ["customer support availability","customer support service","customer support team availability","support team","CUSTOMER SUPPORT TEAM","CUSTOMER SUPPORT TEAM AVAILABILITY","customer support timing","CUSTOMER SUPPORT TIMING","Customer Support Timing"],
            
            },
            "contact_customer_service": {
                "answer": "You can reach us by:\n• Email: support@fenixdigital.com (24/7)\n• Phone: 1-800-123-4567 (Mon-Fri 9AM-6PM EST)\n• Live Chat: Available on our website during business hours\n• Help Center: help.fenixdigital.com (self-service 24/7)\nWe typically respond to emails within 4 business hours.",
                "keywords": ["customer support contact", "representative","customer service","customer service details","contact details"]
            },

            # ===== RETURNS & REFUNDS =====
            "how do I initiate a return": {
                "answer": "Log into your account, go to 'Order History', select the item you wish to return, and click 'Return Item'. Follow the prompts to generate a return authorization and prepaid shipping label if applicable. For service cancellations, go to 'Subscriptions' and click 'Cancel'.",
                "keywords": ["initiate return", "start return", "return item", "request refund", "send back", "return process", "how to return", "return policy", "refund request", "return authorization"]
            },

            # ===== TECHNICAL SUPPORT =====
            "where can I find user guides": {
                "answer": "Our comprehensive Knowledge Base with user guides, tutorials, and documentation is available 24/7 at help.company.com. You can search by topic, product, or keyword. We also have video tutorials on our YouTube channel and webinars scheduled weekly.",
                "keywords": ["user guides", "documentation", "help documentation", "user manuals", "product documentation", "tutorials", "knowledge base", "how-to guides", "instruction manuals", "support documents"]
            },

            "i need technical help": {
                "answer": "Please describe your issue and we'll help! For immediate assistance, check our Knowledge Base at help.company.com. For personalized help, email support@company.com with details and screenshots, or call 1-800-SUPPORT (Mon-Fri 8AM-8PM EST). Include error messages and your account email for faster service.",
                "keywords": ["technical help", "technical issues", "product not working", "technical support", "technical problem", "having issues", "not working", "bug", "error", "need help", "support ticket", "troubleshooting"]
            },

            "is my data secure": {
                "answer": "Absolutely. We use bank-level 256-bit SSL encryption, regular security audits, and comply with GDPR, CCPA, and SOC 2 standards. Data is stored on secure AWS servers with daily backups. We never sell your data. Read our full Security Policy and Privacy Policy on our website.",
                "keywords": ["data secure", "data security", "protect data", "information safe", "privacy", "security measures", "encryption", "data protection", "secure servers", "privacy policy", "security standards", "GDPR", "CCPA"]
            },

            # ===== CAREERS & HIRING =====
            "how can I apply for a job": {
                "answer": "We're always looking for talented people! View all open positions and apply online on our Careers page at company.com/careers. You can filter by department, location, or job type. Create a profile to apply and track your application status.",
                "keywords": ["apply job", "job opportunities", "careers", "hiring", "open positions", "employment", "work with us", "job openings", "career opportunities", "join our team", "job application"]
            },

            "what is your interview process": {
                "answer": "Our process typically includes:\n\n• Initial phone screen with HR (30 min)\n• Technical interview with team members (60 min)\n• Practical skills assessment or case study\n• Final interview with department head\n\nThe entire process usually takes 2-3 weeks. We provide feedback at each stage.",
                "keywords": ["interview process", "hiring process", "interview steps", "what to expect", "recruitment process", "interview stages", "job interview", "hiring steps", "selection process", "interview timeline"]
            }
        }

    def train_model(self):
        """Train a machine learning model on the QA data."""
        print("Training model...")
        
        # Prepare training data
        texts = []
        labels = []
        
        # Add the main questions
        for question, data in self.qa_pairs.items():
            texts.append(question)
            labels.append(question)
            
            # Add keywords as training examples
            for keyword in data["keywords"]:
                texts.append(keyword)
                labels.append(question)
        
        # Add alternative phrasings
        for alt_phrase, main_question in self.alternative_phrasings.items():
            texts.append(alt_phrase)
            labels.append(main_question)
        
        # Create and train the model
        self.model = make_pipeline(
            TfidfVectorizer(ngram_range=(1, 2), max_features=5000),
            MultinomialNB()
        )
        
        # Train the model
        self.model.fit(texts, labels)
        
        # Save the model
        joblib.dump(self.model, self.model_path)
        print(f"Model trained and saved to {self.model_path}")
    
    def predict_question(self, user_input):
        """Use the trained model to predict the most likely question."""
        try:
            predicted = self.model.predict([user_input])[0]
            confidence = max(self.model.predict_proba([user_input])[0])
            
            # Only return prediction if confidence is above threshold
            if confidence > 0.3:  # Adjust this threshold as needed
                return predicted
        except Exception as e:
            print(f"Prediction error: {e}")
        
        return None

    def preprocess_text(self, text):
        """Clean and preprocess input text."""
        text = text.lower().strip()
        text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
        return text

    def similarity_ratio(self, a, b):
        """Calculate similarity ratio between two strings."""
        return SequenceMatcher(None, a, b).ratio()

    def find_best_match(self, user_input):
        """Find the best matching question using multiple strategies."""
        processed_input = self.preprocess_text(user_input)
        
        # 1. Try ML model prediction first
        ml_prediction = self.predict_question(user_input)
        if ml_prediction and ml_prediction in self.qa_pairs:
            return ml_prediction
        
        # 2. Check exact match
        if processed_input in self.qa_pairs:
            return processed_input
        
        # 3. Check alternative phrasings
        if processed_input in self.alternative_phrasings:
            return self.alternative_phrasings[processed_input]
        
        # 4. Check for keyword matches with scoring
        best_match = None
        highest_score = 0
        
        for question, data in self.qa_pairs.items():
            score = 0
            keywords = data["keywords"]
            
            # Score based on keyword matches
            for keyword in keywords:
                if keyword in processed_input:
                    score += 2  # Higher weight for exact keyword matches
            
            # Additional scoring for question similarity
            similarity = self.similarity_ratio(processed_input, self.preprocess_text(question))
            score += similarity * 5  # Weighted similarity score
            
            if score > highest_score:
                highest_score = score
                best_match = question
        
        # Return best match if score is above threshold
        return best_match if highest_score >= 3 else None
    
    def detect_follow_up(self, user_input):
        """Detect if the current input is a follow-up to the previous question."""
        processed_input = self.preprocess_text(user_input)
        
        if not self.conversation_context["last_topic"]:
            return False
            
        # Check for follow-up indicators
        follow_up_indicators = [
            "more about", "tell me more", "what about", "and what", "how about",
            "explain", "details", "elaborate", "can you expand"
        ]
        
        if any(indicator in processed_input for indicator in follow_up_indicators):
            return True
            
        # Check for specific follow-up topics based on last question
        last_question = self.conversation_context["last_question"]
        if last_question and last_question in self.qa_pairs:
            if "follow_ups" in self.qa_pairs[last_question]:
                for topic in self.qa_pairs[last_question]["follow_ups"]:
                    if topic in processed_input:
                        self.conversation_context["follow_up_topic"] = topic
                        return True
        
        return False

    def handle_follow_up(self, user_input):
        """Handle follow-up questions based on context."""
        processed_input = self.preprocess_text(user_input)
        last_question = self.conversation_context["last_question"]
        
        if not last_question or last_question not in self.qa_pairs:
            return None
            
        # Check if we have predefined follow-ups for this question
        if "follow_ups" in self.qa_pairs[last_question]:
            # Check for specific topic follow-ups
            for topic, response in self.qa_pairs[last_question]["follow_ups"].items():
                if topic in processed_input:
                    return response
            
            # Generic "tell me more" response
            if any(word in processed_input for word in ["more", "detail", "explain", "elaborate"]):
                topic_list = ", ".join(self.qa_pairs[last_question]["follow_ups"].keys())
                return f"What specific aspect would you like to know more about? I can tell you about: {topic_list}"
        
        return None

    def get_response(self, user_input):
        """Generate an interactive response based on the question."""
        processed_input = self.preprocess_text(user_input)
        
        # 1. Check for follow-up questions first
        if self.conversation_context["last_question"] and self.detect_follow_up(user_input):
            follow_up_response = self.handle_follow_up(user_input)
            if follow_up_response:
                return follow_up_response
        
        # 2. Check for special commands
        if processed_input == "menu":
            return self.show_menu()
        
        # 3. Find the best matching question
        best_match = self.find_best_match(user_input)
        
        if best_match and best_match in self.qa_pairs:
            # Update conversation context
            self.conversation_context["last_question"] = best_match
            self.conversation_context["last_topic"] = best_match.split()[0]  # First word as general topic
            return self.qa_pairs[best_match]["answer"]
        
        # 4. Check for thanks
        if any(word in processed_input for word in ["thank", "thanks", "appreciate", "thx"]):
            return random.choice(self.responses["thanks"])
        
        # 5. Check for greetings
        if any(greeting in processed_input for greeting in self.greetings):
            return random.choice(self.responses["greeting"])
            
        # 6. Check for farewells
        if any(farewell in processed_input for farewell in self.farewells):
            # Reset conversation context
            self.conversation_context = {
                "last_topic": None,
                "last_question": None,
                "follow_up_expected": False
            }
            return random.choice(self.responses["farewell"])
        
        # 7. If no good match, ask for clarification
        return random.choice(self.responses["default"])

    def show_menu(self):
        """Display interactive menu."""
        menu = "Sure! Here's what I can help you with: 🎯\n\n"
        categories = {
            "Products & Services": [
                "what products do you offer",
                "what services do you provide", 
                "do you provide software solutions",
                "do you offer a free trial",
                "how can I test your service"
            ],
            "Account Help": [
                "i forgot my password how do I reset it"
            ],
            "Billing & Payments": [
                "what payment methods do you accept"
            ],
            "Company Info": [
                "where is your company located"
            ]
        }
        
        for category, questions in categories.items():
            menu += f"📋 {category}:\n"
            for q in questions:
                menu += f"   • {q}\n"
            menu += "\n"
        
        menu += "You can ask these questions in your own words too! 😊"
        return menu

# Initialize chatbot
chatbot = SmartChatbot(retrain=False)

@app.route('/')
def home():
    return render_template('chat.html')

@app.route('/send_message', methods=['POST'])
def send_message():
    user_input = request.json['message']
    response = chatbot.get_response(user_input)
    
    # Format response with line breaks for HTML
    formatted_response = response.replace('\n', '<br>')
    
    return jsonify({'response': formatted_response})

@app.route('/quick_action', methods=['POST'])
def quick_action():
    action = request.json['action']
    actions = {
        "Products": "What products do you offer?",
        "Support": "How can I contact customer service?",
        "Billing": "What payment methods do you accept?",
        "Account": "I forgot my password, how do I reset it?",
        "Menu": "menu"
    }
    
    user_input = actions.get(action, "menu")
    response = chatbot.get_response(user_input)
    formatted_response = response.replace('\n', '<br>')
    
    return jsonify({
        'user_message': user_input,
        'response': formatted_response
    })

if __name__ == '__main__':
    app.run(debug=True)