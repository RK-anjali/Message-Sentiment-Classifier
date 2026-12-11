st.markdown(f"""
        <div class="info-card" style="border-left: 4px solid #34d399; margin-top: 15px;">
            <h4 style="color: #34d399; margin-top:0;">Selected Customer Record</h4>
            <p style="margin-bottom:0;">
                <b>ID:</b> {cust_id} &nbsp;|&nbsp; <b>Name:</b> {cust['name']} &nbsp;|&nbsp; <b>Email:</b> {cust_email}<br>
                <b>Project:</b> {cust['project']} &nbsp;|&nbsp; <b>Status:</b> {cust['status']} ({cust['due']})
            </p>
        </div>
        """, unsafe_allow_html=True)
