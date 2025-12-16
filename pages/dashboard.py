"""Admin dashboard page."""

import streamlit as st

from utils import protected


st.set_page_config(page_title="Dashboard", page_icon="📊")


def handle_logout() -> None:
    """Log out the current user and redirect to login."""
    st.session_state.pop("token", None)
    st.toast("Logged out successfully", icon="🚪")
    st.switch_page("login.py")


def load_page() -> None:
    """Render admin dashboard."""
    protected()

    st.title("📊 Admin Dashboard")
    st.write("Welcome to the Employee Management System Admin Panel!")

    if st.button("Logout"):
        handle_logout()


load_page()
