from main1 import find_customers, generate_reply, get_sentiment, search_policy_rag
import streamlit as st

# Page setup
st.set_page_config(page_title="AI Customer Support Agent", layout="centered")
# Custom background
st.markdown(
    """
<style>
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: linear-gradient(135deg, #fed7b8 0%, #e5b299 45%, #9e5852 78%, #58171b 100%) !important;
        color: #000000 !important;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* White card with black headlines */
    .info-card {
        background-color: #ffe5ec !important;
        padding: 18px !important;
        border-radius: 12px !important;
        border: 2px solid #000000 !important;
        margin-bottom: 15px !important;
        color: #000000 !important;
        font-weight: bold !important;
    }
    .info-card h4, .info-card b, .info-card p, .info-card small {
        color: #000000 !important;
        font-weight: 900 !important;
    }

    /* Textarea */
    div[data-baseweb="textarea"], div[data-baseweb="base-input"], textarea {
        background-color: #ffffff !important;
        color: #000000 !important;
        font-weight: bold !important;
        border: 2px solid #000000 !important;
        border-radius: 8px !important;
    }

    /* All buttons */
    .stButton > button, button[kind="secondary"], button[kind="primary"] {
        background-color: #ffffff !important;
        color: #000000 !important;
        font-weight: 900 !important;
        border: 2px solid #000000 !important;
        border-radius: 8px !important;
    }
    .stButton > button p {
        color: #000000 !important;
        font-weight: 900 !important;
    }
    .stButton > button:hover {
        background-color: #e5e7eb !important;
    }

    /* All box text color */
    [data-testid="stAlert"], [data-testid="stAlert"] > div, [data-testid="stNotification"] {
        background-color: #C08081 !important;
        color: #000000 !important;
        border: 2px solid #000000 !important;
        border-radius: 10px !important;
    }
    [data-testid="stAlert"] * {
        color: #000000 !important;
        font-weight: 900 !important;
    }

    /* Removing last box */
    [data-testid="stCode"], pre {
        display: none !important;
    }

    /* Labels */
    label, label p, .stMarkdown p, h1, h4 {
        color: #000000 !important;
        font-weight: 900 !important;
    }
</style>
""",
    unsafe_allow_html=True,)

# Title section
st.markdown("<h1 style='text-align: center; color: #000000; font-weight: 900; font-size: 52px;'>AI Customer Support Agent</h1>", unsafe_allow_html=True)
st.write("")
# Input box 
user_msg = st.text_area("Paste Customer Message:", height=160)

if st.button("Analyze Message"):
    if user_msg.strip() == "":
        st.warning("Please enter a customer message first.")
    else:
        # save result in session state
        st.session_state.sentiment = get_sentiment(user_msg)
        st.session_state.policy = search_policy_rag(user_msg)
        st.session_state.customers = find_customers(user_msg)
        st.session_state.selected_cust = None

if "customers" in st.session_state:
    sentiment = st.session_state.sentiment
    matched_policy = st.session_state.policy
    matched_customers = st.session_state.customers

    st.write("---")

    # Show sentiment and policies
    st.markdown(f"""
    <div class="info-card" style="border-left: 4px solid #38bdf8;">
        <h4 style="color: #38bdf8; margin-top:0;">Sentiment analysis</h4>
        <p><b>Customer Sentiment:</b> {sentiment}</p>
        <p style="margin-bottom:0;"><b>Matched Company Rule : </b> {matched_policy}</p>
    </div>
    """, unsafe_allow_html=True)

    # Show customer record and handle duplicates
    if len(matched_customers) == 0:
        st.error("No matching customer found in database. Please check the name.")
    # select if dataset have one customer
    elif len(matched_customers) == 1:
        st.session_state.selected_cust = matched_customers[0]
    # show list of customers if have more customer
    else:
        st.warning(f"Multiple customers found ({len(matched_customers)} matches). Select right customer from the list")

        for i, c in enumerate(matched_customers):
            c_id = c.get('id', f"CUST-{101+i}")
            c_email = c.get('email', c['name'].lower().replace(' ', '.') + "@gmail.com")

            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"""
                <div class="info-card" style="padding: 14px; margin-bottom: 10px; border-left: 4px solid #f59e0b;">
                    <p style="margin: 0 0 5px 0; font-size: 16px;">
                        <b>ID:</b> {c_id} &nbsp;|&nbsp; <b>Name:</b> {c['name']}
                    </p>
                    <p style="margin: 0 0 5px 0; font-size: 14px;">
                        <b>Email:</b> {c_email}
                    </p>
                    <p style="margin: 0; font-size: 14px;">
                        <b>Project:</b> {c['project']} &nbsp;|&nbsp; <b>Status:</b> {c['status']}
                    </p>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.write("")
                if st.button("Select", key=f"select_btn_{i}"):
                    st.session_state.selected_cust = c

    # write the email according to the result
    if st.session_state.selected_cust is not None:
        cust = st.session_state.selected_cust
        cust_id = cust.get('id', "CUST-101")
        cust_email = cust.get('email', cust['name'].lower().replace(' ', '.') + "@gmail.com")

        st.markdown(f"""
        <div class="info-card" style="border-left: 4px solid #34d399; margin-top: 15px;">
            <h4 style="color: #34d399; margin-top:0;">Selected Customer Record</h4>
            <p style="margin-bottom:0;">
                <b>ID:</b> {cust_id} &nbsp;&nbsp; <b>Name:</b> {cust['name']} &nbsp;&nbsp; <b>Email:</b> {cust_email}<br>
                <b>Project:</b> {cust['project']} &nbsp;&nbsp; <b>Status:</b> {cust['status']} ({cust['due']})
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Edit reply
        draft_reply = generate_reply(cust, sentiment, matched_policy)
        st.markdown("<h4 style='color: #fbbf24;'>Suggested reply (Edit & Update)</h4>", unsafe_allow_html=True)

        final_reply = st.text_area("Edit reply email:", value=draft_reply, height=190, key=f"reply_box_{cust['name']}")

        if st.button("Approve & Send Reply"):
            st.success(f"Reply updated and sent to {cust['name']}!")
            st.code(final_reply, language=None)
