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

# Project Structure

Show Code
Download diagram SVG

# How to Run Locally

1. Clone the repository:bash
git clone https://github.com/your-username/Customer-Sentiment-Analysis.git
cd Customer-Sentiment-Analysis
Use code with caution.
2. Install required libraries:bash
pip install -r requirements.txt
Use code with caution.
3. Run the Streamlit web app:bash
streamlit run message_ui.py
Use code with caution.

# Model Evaluation

The classification model was evaluated using:
• Cross-Validation & Accuracy Score (Comparing Logistic Regression & Naive Bayes)
• Classification Report (Precision, Recall, F1-Score)
• Confusion Matrix & Multi-class ROC-AUC Curve
