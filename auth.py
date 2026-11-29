
import streamlit as st
from database import register_user, login_user

def show_auth():

    st.title("🏠 House Price Prediction")
    st.subheader("Login / Signup")

    tab1, tab2 = st.tabs(["Login", "Signup"])

    with tab1:
        st.write("Login to your account")

        username = st.text_input("Username", key="login_user")
        password = st.text_input(
            "Password",
            type="password",
            key="login_pass"
        )

        if st.button("Login"):
            if login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success("Login Successful!")
                st.rerun()
            else:
                st.error("Invalid username or password")

    with tab2:
        st.write("Create a new account")

        new_username = st.text_input(
            "Create Username",
            key="signup_user"
        )

        new_password = st.text_input(
            "Create Password",
            type="password",
            key="signup_pass"
        )

        if st.button("Signup"):
            if new_username and new_password:
                result = register_user(new_username, new_password)

                if result:
                    st.success("Account created successfully!")
                else:
                    st.error("Username already exists")
            else:
                st.warning("Please enter username and password")
