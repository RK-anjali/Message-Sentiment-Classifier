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
