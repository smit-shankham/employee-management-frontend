"""Departments management page for the Employee Management System."""

import streamlit as st

from utils import api_delete, api_get, api_post, api_put, protected


st.set_page_config(page_title="Departments", page_icon="🏢")


def load_page() -> None:
    """Render departments CRUD interface."""
    protected()

    st.title("🏢 Manage Departments")

    action = st.radio("Action", ["View All", "Add", "Update", "Delete"])

    if action == "View All":
        view_departments()
    elif action == "Add":
        add_department()
    elif action == "Update":
        update_department()
    elif action == "Delete":
        delete_department()


def view_departments() -> None:
    """Display all departments."""
    res = api_get("/departments")

    if res and res.get("status") == "success":
        st.dataframe(res["data"])
        st.toast("Departments loaded successfully", icon="✅")
    else:
        st.warning("No departments found")


def add_department() -> None:
    """Add a new department."""
    name = st.text_input("Department Name")

    if st.button("Add Department"):
        if not name.strip():
            st.error("Department name is required")
            return

        res = api_post("/departments", {"name": name})

        if res and res.get("status") == "success":
            st.toast("Department added successfully", icon="🎉")
            st.rerun()
        else:
            st.error(res.get("message", "Failed to add department"))


def update_department() -> None:
    """Update an existing department."""
    dept_id = st.number_input("Department ID", min_value=1, step=1)
    name = st.text_input("New Department Name")

    if st.button("Update Department"):
        if not name.strip():
            st.error("New department name is required")
            return

        res = api_put(f"/departments/{dept_id}", {"name": name})

        if res and res.get("status") == "success":
            st.toast("Department updated successfully", icon="✅")
            st.rerun()
        else:
            st.error(res.get("message", "Department not found"))


def delete_department() -> None:
    """Delete a department."""
    dept_id = st.number_input("Department ID", min_value=1, step=1)

    if st.button("Delete Department"):
        res = api_delete(f"/departments/{dept_id}")

        if res and res.get("status") == "success":
            st.toast("Department deleted successfully", icon="🗑️")
            st.rerun()
        else:
            st.error(res.get("message", "Department not found"))


load_page()
