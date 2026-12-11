import csv
import os
import re
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CUSTOMERS_DATA = os.path.join(BASE_DIR, "customers.csv")
COMPANY_POLICIES = os.path.join(BASE_DIR, "policies.csv")

# Load trained ML sentiment model
MODEL_PATH = os.path.join(BASE_DIR, "sentiment_model.pkl")
VEC_PATH = os.path.join(BASE_DIR, "sentiment_vectorizer.pkl")

sentiment_model = joblib.load(MODEL_PATH)
sentiment_vectorizer = joblib.load(VEC_PATH)
# Function to read data of user from CSV file
def load_customers():
    customers = []
    if os.path.exists(CUSTOMERS_DATA):
        with open(CUSTOMERS_DATA, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                customers.append(row)
    else:
        print("customers.csv file not found ")
    return customers
# Function to read rules/policies from CSV file
def load_policies():
    policies = []
    if os.path.exists(COMPANY_POLICIES):
        with open(COMPANY_POLICIES, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                policies.append(row)
    else:
        print("policies.csv file not found ")
    return policies
# Function to check sentiment using ML Model
def get_sentiment(message):
    clean_msg = re.sub(r'[^a-z\s]', '', str(message).lower()).strip()
    msg_num = sentiment_vectorizer.transform([clean_msg])
    pred = sentiment_model.predict(msg_num)[0]

    if pred == 0:
        return "Negative / Angry"
    elif pred == 2:
        return "Positive / Happy"
    else:
        return "Neutral / Inquiry"
# Function to search matching company policies using TF-IDF Similarity
def search_policy_rag(message):
    policies_data = load_policies()
    best_rule = "Policy: Our team responds to client queries within 24 hours."

    if not policies_data:
        return best_rule

    topics = [policy["topic"] for policy in policies_data]
# Compare customer message with policy topics using TF-IDF
    rag_vec = TfidfVectorizer()
    all_texts = topics + [message]
    tfidf_matrix = rag_vec.fit_transform(all_texts)

    scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])[0]
    best_index = scores.argmax()

    if scores[best_index] > 0.1:
        best_rule = policies_data[best_index]["rule"]

    return best_rule
# Function to find customer name in data
def find_customers(message):
    customers_data = load_customers()
    msg_lower = message.lower()
    found_list = []

    for cust in customers_data:
        full_name = cust["name"].lower()
        first_name = full_name.split()[0]

        if full_name in msg_lower or first_name in msg_lower:
            found_list.append(cust)

    return found_list
# Function to generate reply
def generate_reply(customer, sentiment, policy_rule):
    name = customer["name"]
    project = customer["project"]
    status = customer["status"]
    due = customer["due"]

    if "Negative" in sentiment:
        opening = f"Dear {name},\n\nWe sincerely apologize for the inconvenience regarding {project}. We have marked this as high priority."
    elif "Positive" in sentiment:
        opening = f"Dear {name},\n\nThank you so much for your kind feedback. We are glad you are happy with {project}."
    else:
        opening = f"Dear {name},\n\nThank you for contacting us regarding your {project}."

    body = f"\n\nCurrent Project Status: {status} (Timeline: {due}).\nCompany Policy: {policy_rule}"
    closing = "\n\nPlease let us know if you need any other help.\nBest Regards"
    return opening + body + closing
# Run in Terminal
if __name__ == "__main__":
    print("=== Customer Sentiment & Auto-Reply System ===")
    while True:
        user_msg = input("\nEnter customer message (or type 'exit' to stop): ")
        if user_msg.lower() == 'exit':
            break

        sentiment = get_sentiment(user_msg)
        policy = search_policy_rag(user_msg)
        customers = find_customers(user_msg)

        print("\nDetected Sentiment:", sentiment)

        if customers:
            for cust in customers:
                print("\n--- Generated Reply ---")
                print(generate_reply(cust, sentiment, policy))
        else:
            dummy_cust = {"name": "Valued Customer", "project": "Your Project", "status": "In Progress", "due": "As Scheduled"}
            print("\n--- Generated Reply ---")
            print(generate_reply(dummy_cust, sentiment, policy))
