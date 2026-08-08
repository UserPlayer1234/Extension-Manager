import streamlit as st

import src.backend.api as api

from src.backend.Extension import Extension

# Set login state variables
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "creds" not in st.session_state:
    st.session_state.creds = None

def login():
    if st.button("Login with Google", disabled=st.session_state.logged_in):
        st.session_state.logged_in = True
        st.rerun()

    if st.session_state.logged_in:
        # CREATE authorization credentials
        creds = api.Create.authorization_creds()
        st.session_state.creds = creds
        
        # READ settings
        settings = api.Read.settings(st.secrets.instructor_id)
        if "form_id" not in st.session_state:
            st.session_state.form_id = settings.get('form_id')
        if "form_url" not in st.session_state:
            st.session_state.form_url = settings.get('form_url')
        
        # READ extension requests from form
        if "extensions" not in st.session_state:
            st.session_state.extensions = api.Read.form_extension_requests(creds, st.session_state.form_id, st.session_state.form_url)

        # UPDATE extensions database
        api.Update.extensions_database(st.secrets.instructor_id, st.session_state.extensions)

        # UPDATE extensions session
        api.Update.extensions_session(st.secrets.instructor_id, st.session_state.extensions)
        
        # Setting extension state variables
        if "extension_placeholder" not in st.session_state:
            st.session_state.extension_placeholder = Extension()

        if "extensions_iter" not in st.session_state:
            st.session_state.extensions_iter = iter(st.session_state.extensions.values())

        if "current_extension" not in st.session_state:
            st.session_state.current_extension = next(st.session_state.extensions_iter, st.session_state.extension_placeholder)

        st.rerun()

@st.dialog('Logging into Google...', dismissible=False)
def auth_url_popup(auth_url):
    st.write('Please follow the link below to log into Google.')
    st.write(auth_url)

# Define pages
login_pg = st.Page(login, title="Login Page")
form_pg = st.Page("_pages/extensions_form.py", title="Extension Form")
table_pg = st.Page("_pages/extensions_table.py", title="Extension Table")
approver_pg = st.Page("_pages/extensions_approver.py", title="Extension Approver")

# Display pages based on logged in state
if st.session_state.logged_in and st.session_state.creds:
    pg = st.navigation([form_pg, table_pg, approver_pg])
else:
    pg = st.navigation([login_pg])

pg.run()