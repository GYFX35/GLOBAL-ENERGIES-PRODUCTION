import sys
import os
import unittest
import json
import uuid
from datetime import datetime

# Add the project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.api.main import app
from src.projects.db import DATA_FILE

class TestMaintenanceAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

        # Backup data file
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                self.backup_data = f.read()
        else:
            self.backup_data = "[]"

        # Create a test project
        self.test_project = {
            "id": str(uuid.uuid4()),
            "name": "Test Energy Plant",
            "owner": "Test Owner",
            "category": "Energies",
            "maintenance_issues": []
        }
        with open(DATA_FILE, 'w') as f:
            json.dump([self.test_project], f)

    def tearDown(self):
        # Restore data file
        with open(DATA_FILE, 'w') as f:
            f.write(self.backup_data)

    def test_add_maintenance_issue(self):
        issue_data = {
            "title": "Leaking Pipe",
            "description": "Minor leak in cooling system",
            "priority": "Medium"
        }
        response = self.app.post(f"/projects/{self.test_project['id']}/maintenance",
                                 data=json.dumps(issue_data),
                                 content_type='application/json')

        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['title'], "Leaking Pipe")
        self.assertEqual(data['status'], "Open")

        # Verify it was saved to the project
        with open(DATA_FILE, 'r') as f:
            projects = json.load(f)
            self.assertEqual(len(projects[0]['maintenance_issues']), 1)
            self.assertEqual(projects[0]['maintenance_issues'][0]['title'], "Leaking Pipe")

    def test_update_maintenance_issue(self):
        # First add an issue
        issue_id = str(uuid.uuid4())
        issue = {
            "id": issue_id,
            "title": "Faulty Sensor",
            "status": "Open",
            "priority": "High",
            "reported_at": datetime.now().isoformat()
        }

        with open(DATA_FILE, 'r') as f:
            projects = json.load(f)
        projects[0]['maintenance_issues'] = [issue]
        with open(DATA_FILE, 'w') as f:
            json.dump(projects, f)

        # Now update it
        update_data = {"status": "Resolved"}
        response = self.app.patch(f"/projects/{self.test_project['id']}/maintenance/{issue_id}",
                                  data=json.dumps(update_data),
                                  content_type='application/json')

        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], "Resolved")

        # Verify it was updated in the file
        with open(DATA_FILE, 'r') as f:
            projects = json.load(f)
            self.assertEqual(projects[0]['maintenance_issues'][0]['status'], "Resolved")

if __name__ == '__main__':
    unittest.main()
