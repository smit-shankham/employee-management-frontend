"""Employee extra information management page."""

from datetime import date

import streamlit as st

from utils import api_delete, api_get, api_post, api_put, protected


st.set_page_config(page_title="Employee Info", page_icon="📝")


def load_page() -> None:
    """Render employee extra information CRUD interface."""
    protected()

    st.title("📝 Employee Extra Information")

    action = st.radio("Action", ["View All", "Add", "Update", "Delete"])

    if action == "View All":
        view_employee_info()
    elif action == "Add":
        add_employee_info()
    elif action == "Update":
        update_employee_info()
    elif action == "Delete":
        delete_employee_info()


def view_employee_info() -> None:
    """Display all employee extra information."""
    res = api_get("/employee_info")

    if res and res.get("status") == "success":
        st.dataframe(res["data"])
        st.toast("Employee info loaded successfully", icon="✅")
    else:
        st.warning("No employee info found")


def add_employee_info() -> None:
    """Add extra information for an employee."""
    address = st.text_input("Address")
    phone = st.text_input("Phone")
    emergency_phone = st.text_input("Emergency Phone")
    joining_date = st.date_input("Joining Date", value=date.today())
    employee_id = st.number_input("Employee ID", min_value=1, step=1)

    if st.button("Add Info"):
        if not address.strip() or not phone.strip():
            st.error("Address and phone are required")
            return

        payload = {
            "address": address,
            "phone": phone,
            "emergency_phone": emergency_phone,
            "joining_date": joining_date.isoformat(),
            "employee_id": int(employee_id),
        }

        res = api_post("/employee_info", payload)

        if res and res.get("status") == "success":
            st.toast("Employee info added successfully", icon="🎉")
            st.rerun()
        else:
            st.error(res.get("message", "Failed to add employee info"))


def update_employee_info() -> None:
    """Update existing employee extra information."""
    info_id = st.number_input("Info ID", min_value=1, step=1)

    address = st.text_input("New Address")
    phone = st.text_input("New Phone")
    emergency_phone = st.text_input("New Emergency Phone")
    joining_date = st.date_input("New Joining Date", value=None)

    payload = {}

    if address.strip():
        payload["address"] = address
    if phone.strip():
        payload["phone"] = phone
    if emergency_phone.strip():
        payload["emergency_phone"] = emergency_phone
    if joining_date:
        payload["joining_date"] = joining_date.isoformat()

    if st.button("Update Info"):
        if not payload:
            st.warning("Nothing to update")
            return

        res = api_put(f"/employee_info/{info_id}", payload)

        if res and res.get("status") == "success":
            st.toast("Employee info updated successfully", icon="✅")
            st.rerun()
        else:
            st.error(res.get("message", "Employee info not found"))


def delete_employee_info() -> None:
    """Delete employee extra information."""
    info_id = st.number_input("Info ID", min_value=1, step=1)

    if st.button("Delete Info"):
        res = api_delete(f"/employee_info/{info_id}")

        if res and res.get("status") == "success":
            st.toast("Employee info deleted successfully", icon="🗑️")
            st.rerun()
        else:
            st.error(res.get("message", "Employee info not found"))


load_page()
