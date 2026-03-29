import random

class EnterpriseTools:
    @staticmethod
    def create_email(name):
        return {"step": "email", "status": "success", "data": f"{name.lower().replace(' ', '.')}@corp.com"}

    @staticmethod
    def create_jira_account(name):
        # Simulate 70% failure for testing the Recovery Agent
        if random.random() < 0.7:
            raise Exception("Jira API Timeout")
        return {"step": "jira", "status": "success", "jira_id": f"JIRA-{random.randint(100, 999)}"}

    @staticmethod
    def assign_buddy(role):
        buddy = "Amit S." if "Engineer" in role else "Sarah L."
        return {"step": "buddy", "status": "success", "buddy": buddy}