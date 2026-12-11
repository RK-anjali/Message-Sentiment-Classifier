# Message-Sentiment-Classifier
A Machine Learning web application built with Python and Streamlit that classifies customer messages into Positive, Neutral, or Negative sentiments and generates automated responses in real time.

# Features
• Modular Architecture: Cleanly separated codebase for configuration, customer handling, sentiment prediction, and response generation.
• Sentiment Classification: Uses TF-IDF Vectorization and Logistic Regression to accurately detect customer emotion (Positive / Happy, Neutral / Inquiry, Negative / Angry).
• Automated Smart Replies: Generates context-aware responses based on the detected sentiment.
• Interactive Web Interface: User-friendly Streamlit dashboard (message_ui.py) for real-time message testing.

# Tech Stack
• Language: Python
• Libraries: pandas, scikit-learn, matplotlib, joblib, streamlit

## 📂 Project Structure
```text
├── config.py                   # Configuration settings, file paths, and labels
├── customer_part.py            # Customer input and data handling module
├── sentiment_part.py           # Sentiment prediction logic
├── reply_part.py               # Automated response generation module
├── message_ui.py               # Streamlit web application interface
├── main1.py                    # Main script integrating all modules
├── train.ipynb                 # Model training, evaluation, and graphs
├── sentiment_model.pkl         # Saved Logistic Regression model
├── sentiment_vectorizer.pkl    # Saved TF-IDF vectorizer
├── sentiment_data.csv          # Dataset used for training
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
```

Show Code
Download diagram SVG

# How to Run Locally

1. Clone the repository:bash
https://github.com/anjalisaini7296-alt/Message-Sentiment-Classifier.git   
cd Customer-Sentiment-Analysis
Use code with caution.
3. Install required libraries:bash
pip install -r requirements.txt
Use code with caution.
4. Run the Streamlit web app:bash
streamlit run message_ui.py
Use code with caution.

# Model Evaluation

The classification model was evaluated using:
• Cross-Validation & Accuracy Score (Comparing Logistic Regression & Naive Bayes)
• Classification Report (Precision, Recall, F1-Score)
• Confusion Matrix & Multi-class ROC-AUC Curve
