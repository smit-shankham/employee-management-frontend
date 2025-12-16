"""Admin login page."""

import streamlit as st

from utils import api_post


st.set_page_config(page_title="Login", page_icon="🔐")


def redirect_if_logged_in() -> None:
    """Redirect to dashboard if user is already authenticated."""
    if st.session_state.get("token"):
        st.switch_page("pages/dashboard.py")


def handle_login(email: str, password: str) -> None:
    """Authenticate admin user and store access token."""
    if not email.strip() or not password.strip():
        st.error("Email and password are required")
        return

    payload = {"email": email, "password": password}
    res = api_post("/auth/login", payload, allow_unauth=True)

    if res and res.get("status") == "success":
        st.session_state.token = res["data"]["access_token"]
        st.toast("Login successful", icon="🔓")
        st.switch_page("pages/dashboard.py")
    else:
        st.error(res.get("message", "Invalid email or password"))


redirect_if_logged_in()

st.title("🔐 Admin Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):
    handle_login(email, password)
