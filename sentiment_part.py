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
