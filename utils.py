"""Utility helpers for Streamlit frontend."""

import os

import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")


def protected() -> None:
    """Redirect to login page if user is not authenticated."""
    if not st.session_state.get("token"):
        st.switch_page("login.py")


def _request(
    method: str,
    endpoint: str,
    payload: dict | None = None,
    allow_unauth: bool = False,
):
    """Send an HTTP request to the backend API."""
    headers = {"Content-Type": "application/json"}

    if not allow_unauth:
        token = st.session_state.get("token")
        if not token:
            st.switch_page("login.py")
        headers["Authorization"] = f"Bearer {token}"

    url = f"{API_URL}/{endpoint.lstrip('/')}"

    try:
        resp = requests.request(method, url, json=payload, headers=headers, timeout=10)

        if resp.status_code == 401:
            st.error("Session expired. Please login again.")
            st.session_state.token = None
            st.switch_page("login.py")
            return None

        try:
            return resp.json()
        except ValueError:
            st.error("Invalid server response")
            return None

    except requests.RequestException:
        st.error("Unable to connect to backend API")
        return None


def api_get(endpoint: str, allow_unauth: bool = False):
    """Send a GET request."""
    return _request("GET", endpoint, allow_unauth=allow_unauth)


def api_post(endpoint: str, payload: dict, allow_unauth: bool = False):
    """Send a POST request."""
    return _request("POST", endpoint, payload=payload, allow_unauth=allow_unauth)


def api_put(endpoint: str, payload: dict):
    """Send a PUT request."""
    return _request("PUT", endpoint, payload=payload)


def api_delete(endpoint: str):
    """Send a DELETE request."""
    return _request("DELETE", endpoint)
