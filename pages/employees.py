"""Employees management page."""

import streamlit as st

from utils import api_delete, api_get, api_post, api_put, protected


st.set_page_config(page_title="Employees", page_icon="👨‍💼")


def load_page() -> None:
    """Render employees CRUD interface."""
    protected()

    st.title("👨‍💼 Manage Employees")

    action = st.radio("Action", ["View All", "Add", "Update", "Delete"])

    if action == "View All":
        view_employees()
    elif action == "Add":
        add_employee()
    elif action == "Update":
        update_employee()
    elif action == "Delete":
        delete_employee()


def view_employees() -> None:
    """Display all employees."""
    res = api_get("/employees")

    if res and res.get("status") == "success":
        st.dataframe(res["data"])
        st.toast("Employees loaded successfully", icon="✅")
    else:
        st.warning("No employees found")


def add_employee() -> None:
    """Add a new employee."""
    name = st.text_input("Name")
    position = st.text_input("Position")
    salary = st.number_input("Salary", min_value=0.0, format="%.2f")
    department_id = st.number_input("Department ID", min_value=1, step=1)

    if st.button("Add Employee"):
        if not name.strip() or not position.strip():
            st.error("Name and position are required")
            return

        payload = {
            "name": name,
            "position": position,
            "salary": salary,
            "department_id": int(department_id),
        }

        res = api_post("/employees", payload)

        if res and res.get("status") == "success":
            st.toast("Employee added successfully", icon="🎉")
            st.rerun()
        else:
            st.error(res.get("message", "Failed to add employee"))


def update_employee() -> None:
    """Update an existing employee."""
    employee_id = st.number_input("Employee ID", min_value=1, step=1)

    name = st.text_input("New Name")
    position = st.text_input("New Position")
    salary = st.number_input("New Salary", min_value=0.0, format="%.2f")
    department_id = st.number_input("New Department ID", min_value=1, step=1)

    payload = {}

    if name.strip():
        payload["name"] = name
    if position.strip():
        payload["position"] = position
    if salary > 0:
        payload["salary"] = salary
    if department_id:
        payload["department_id"] = int(department_id)

    if st.button("Update Employee"):
        if not payload:
            st.warning("Nothing to update")
            return

        res = api_put(f"/employees/{employee_id}", payload)

        if res and res.get("status") == "success":
            st.toast("Employee updated successfully", icon="✅")
            st.rerun()
        else:
            st.error(res.get("message", "Employee not found"))


def delete_employee() -> None:
    """Delete an employee."""
    employee_id = st.number_input("Employee ID", min_value=1, step=1)

    if st.button("Delete Employee"):
        res = api_delete(f"/employees/{employee_id}")

        if res and res.get("status") == "success":
            st.toast("Employee deleted successfully", icon="🗑️")
            st.rerun()
        else:
            st.error(res.get("message", "Employee not found"))


load_page()
