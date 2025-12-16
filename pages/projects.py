"""Projects management page."""

import streamlit as st

from utils import api_delete, api_get, api_post, api_put, protected


st.set_page_config(page_title="Projects", page_icon="📁")


def load_page() -> None:
    """Render projects CRUD interface."""
    protected()

    st.title("📁 Manage Projects")

    action = st.radio("Action", ["View All", "Add", "Update", "Delete"])

    if action == "View All":
        view_projects()
    elif action == "Add":
        add_project()
    elif action == "Update":
        update_project()
    elif action == "Delete":
        delete_project()


def view_projects() -> None:
    """Display all projects."""
    res = api_get("/projects")

    if res and res.get("status") == "success":
        st.dataframe(res["data"])
        st.toast("Projects loaded successfully", icon="✅")
    else:
        st.warning("No projects found")


def add_project() -> None:
    """Add a new project."""
    project_name = st.text_input("Project Name")
    department_id = st.number_input("Department ID", min_value=1, step=1)

    if st.button("Add Project"):
        if not project_name.strip():
            st.error("Project name is required")
            return

        payload = {
            "project_name": project_name,
            "department_id": int(department_id),
        }

        res = api_post("/projects", payload)

        if res and res.get("status") == "success":
            st.toast("Project added successfully", icon="🎉")
            st.rerun()
        else:
            st.error(res.get("message", "Failed to add project"))


def update_project() -> None:
    """Update an existing project."""
    project_id = st.number_input("Project ID", min_value=1, step=1)

    project_name = st.text_input("New Project Name")
    department_id = st.number_input("New Department ID", min_value=1, step=1)

    payload = {}

    if project_name.strip():
        payload["project_name"] = project_name
    if department_id:
        payload["department_id"] = int(department_id)

    if st.button("Update Project"):
        if not payload:
            st.warning("Nothing to update")
            return

        res = api_put(f"/projects/{project_id}", payload)

        if res and res.get("status") == "success":
            st.toast("Project updated successfully", icon="✅")
            st.rerun()
        else:
            st.error(res.get("message", "Project not found"))


def delete_project() -> None:
    """Delete a project."""
    project_id = st.number_input("Project ID", min_value=1, step=1)

    if st.button("Delete Project"):
        res = api_delete(f"/projects/{project_id}")

        if res and res.get("status") == "success":
            st.toast("Project deleted successfully", icon="🗑️")
            st.rerun()
        else:
            st.error(res.get("message", "Project not found"))


load_page()
