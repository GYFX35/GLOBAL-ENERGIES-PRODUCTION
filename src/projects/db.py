import json
import os
from src.projects.models import Project

DATA_FILE = "data/projects.json"

def load_projects():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)
        return []

    with open(DATA_FILE, "r") as f:
        try:
            projects_data = json.load(f)
        except json.JSONDecodeError:
            return []

    # Ensure all projects have the required fields to avoid conflicts with older data
    updated = False
    for project in projects_data:
        if "energy_type" not in project:
            project["energy_type"] = "General"
            updated = True
        if "region" not in project:
            project["region"] = "Global"
            updated = True
        if "funding_goal" not in project:
            project["funding_goal"] = 0
            updated = True
        if "current_funding" not in project:
            project["current_funding"] = 0
            updated = True
        if "collaborators" not in project:
            project["collaborators"] = []
            updated = True
        if "category" not in project:
            project["category"] = "Energies"
            updated = True
        if "status" not in project:
            project["status"] = "Planning"
            updated = True
        if "technical_details" not in project:
            project["technical_details"] = {}
            updated = True
        if "financial_breakdown" not in project:
            project["financial_breakdown"] = {}
            updated = True
        if "partners" not in project:
            project["partners"] = []
            updated = True
        if "maintenance_issues" not in project:
            project["maintenance_issues"] = []
            updated = True

    if updated:
        save_projects(projects_data)

    return projects_data

def save_projects(projects):
    with open(DATA_FILE, "w") as f:
        json.dump(projects, f, indent=4)

def add_project(project):
    projects = load_projects()
    projects.append(project.to_dict())
    save_projects(projects)

def get_project(project_id):
    projects = load_projects()
    for project in projects:
        if project["id"] == project_id:
            return project
    return None

def add_collaborator(project_id, collaborator):
    projects = load_projects()
    for project in projects:
        if project["id"] == project_id:
            if collaborator not in project["collaborators"]:
                project["collaborators"].append(collaborator)
            break
    save_projects(projects)

def add_funding(project_id, amount):
    projects = load_projects()
    project_found = None
    for project in projects:
        if project["id"] == project_id:
            project["current_funding"] = project.get("current_funding", 0) + amount
            project_found = project
            break
    if project_found:
        save_projects(projects)
    return project_found