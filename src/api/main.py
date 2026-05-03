import sys
import os
import uuid
from datetime import datetime
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from flask import Flask, request, jsonify, send_from_directory
from src.projects.models import Project
from src.projects.db import load_projects, add_project, get_project, add_collaborator, add_funding, save_projects

app = Flask(__name__, static_folder=os.path.abspath('src/frontend'))

@app.route("/projects", methods=["POST"])
def create_project():
    data = request.get_json()
    if not data or "name" not in data or "owner" not in data:
        return jsonify({"error": "Missing project name or owner"}), 400

    project = Project(
        name=data["name"],
        description=data.get("description", ""),
        owner=data["owner"],
        energy_type=data.get("energy_type", "General"),
        region=data.get("region", "Global"),
        funding_goal=float(data.get("funding_goal", 0)),
        category=data.get("category", "Energies"),
        status=data.get("status", "Planning"),
        technical_details=data.get("technical_details", {}),
        financial_breakdown=data.get("financial_breakdown", {}),
        partners=data.get("partners", [])
    )
    add_project(project)
    return jsonify(project.to_dict()), 201

@app.route("/projects", methods=["GET"])
def list_projects():
    projects = load_projects()
    return jsonify(projects)

@app.route("/projects/<project_id>", methods=["GET"])
def view_project(project_id):
    project = get_project(project_id)
    if project:
        return jsonify(project)
    return jsonify({"error": "Project not found"}), 404

@app.route("/projects/<project_id>", methods=["PATCH"])
def update_project(project_id):
    data = request.get_json()
    projects = load_projects()
    project_found = None
    for project in projects:
        if project["id"] == project_id:
            project.update(data)
            project_found = project
            break

    if project_found:
        save_projects(projects)
        return jsonify(project_found)
    return jsonify({"error": "Project not found"}), 404

@app.route("/projects/<project_id>/collaborators", methods=["POST"])
def add_project_collaborator(project_id):
    data = request.get_json()
    if not data or "collaborator" not in data:
        return jsonify({"error": "Missing collaborator"}), 400

    project = get_project(project_id)
    if not project:
        return jsonify({"error": "Project not found"}), 404

    add_collaborator(project_id, data["collaborator"])
    return jsonify({"message": "Collaborator added successfully"})

@app.route("/projects/<project_id>/fund", methods=["POST"])
def fund_project(project_id):
    data = request.get_json()
    if not data or "amount" not in data:
        return jsonify({"error": "Missing amount"}), 400

    try:
        amount = float(data["amount"])
    except ValueError:
        return jsonify({"error": "Invalid amount"}), 400

    project = add_funding(project_id, amount)
    if project:
        return jsonify(project)
    return jsonify({"error": "Project not found"}), 404

@app.route("/projects/<project_id>/maintenance", methods=["POST"])
def add_maintenance_issue(project_id):
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Missing issue title"}), 400

    projects = load_projects()
    project_found = None
    for project in projects:
        if project["id"] == project_id:
            issue = {
                "id": str(uuid.uuid4()),
                "title": data["title"],
                "description": data.get("description", ""),
                "status": "Open",
                "priority": data.get("priority", "Medium"),
                "reported_at": datetime.now().isoformat(),
                "reported_by": data.get("reported_by", "System")
            }
            if "maintenance_issues" not in project:
                project["maintenance_issues"] = []
            project["maintenance_issues"].append(issue)
            project_found = project
            break

    if project_found:
        save_projects(projects)
        return jsonify(issue), 201
    return jsonify({"error": "Project not found"}), 404

@app.route("/projects/<project_id>/maintenance/<issue_id>", methods=["PATCH"])
def update_maintenance_issue(project_id, issue_id):
    data = request.get_json()
    projects = load_projects()
    project_found = None
    issue_found = None
    for project in projects:
        if project["id"] == project_id:
            for issue in project.get("maintenance_issues", []):
                if issue["id"] == issue_id:
                    issue.update(data)
                    issue_found = issue
                    break
            project_found = project
            break

    if issue_found:
        save_projects(projects)
        return jsonify(issue_found)
    return jsonify({"error": "Issue or Project not found"}), 404

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == "__main__":
    app.run(debug=True)