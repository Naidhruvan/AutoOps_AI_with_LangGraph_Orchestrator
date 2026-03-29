from langgraph.graph import StateGraph, END
from app.core.state import WorkflowState
from .tools import EnterpriseTools

class AutoOpsEngine:
    def __init__(self):
        self.tools = EnterpriseTools()
        workflow = StateGraph(WorkflowState)
        
        workflow.add_node("planner", self.plan_step)
        workflow.add_node("executor", self.execute_step)
        workflow.add_node("recovery", self.recovery_step)
        
        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "executor")
        
        workflow.add_conditional_edges(
            "executor",
            self.decide_next_node,
            {
                "next_task": "executor",
                "recover": "recovery",
                "done": END
            }
        )
        
        workflow.add_edge("recovery", "executor")
        self.app = workflow.compile()

    def plan_step(self, state: WorkflowState):
        plan = [
            {"id": "email", "name": "Create Email"},
            {"id": "jira", "name": "Create Jira"},
            {"id": "buddy", "name": "Assign Buddy"}
        ]
        return {
            "plan": plan, 
            "current_step": 0, 
            "status": "active",
            "audit_trail": [{"agent": "Planner", "action": "Plan Generated"}]
        }

    def execute_step(self, state: WorkflowState):
        # We use a local variable so we don't accidentally loop on the same index
        idx = state["current_step"]
        task = state["plan"][idx]["id"]
        
        try:
            res = {}
            if task == "email": res = self.tools.create_email(state["input_data"]["name"])
            elif task == "jira": res = self.tools.create_jira_account(state["input_data"]["name"])
            elif task == "buddy": res = self.tools.assign_buddy(state["input_data"]["role"])
            
            # SUCCESS PATH: Increment the step here! 
            # Returning it in this dictionary is the ONLY way LangGraph saves it.
            return {
                "results": [res],
                "current_step": idx + 1, 
                "status": "active",
                "audit_trail": [{"agent": "Executor", "action": f"Finished {task}"}]
            }
        except Exception as e:
            # FAILURE PATH: Do NOT increment step. Stay on current step for recovery.
            return {
                "status": "failed",
                "audit_trail": [{"agent": "Executor", "action": f"Failed {task}", "error": str(e)}]
            }

    def decide_next_node(self, state: WorkflowState):
        # 1. If the status is 'failed', we MUST recover
        if state["status"] == "failed":
            return "recover"
        
        # 2. If it was escalated, we stop and tell the user
        if state["status"] == "escalated":
            # We don't change the status here, just end the graph
            return "done"
        
        # 3. If we finished all steps in the plan
        if state["current_step"] >= len(state["plan"]):
            # Change status to completed so the UI looks nice
            state["status"] = "completed" 
            return "done"
        
        return "next_task"

    def recovery_step(self, state: WorkflowState):
        idx = state["current_step"]
        curr_task = state["plan"][idx]["id"]
        retries = state["retry_count"].get(curr_task, 0)
        
        if retries < 2:
            new_retries = state["retry_count"].copy()
            new_retries[curr_task] = retries + 1
            return {
                "retry_count": new_retries,
                "status": "active",
                "audit_trail": [{"agent": "Recovery", "action": f"Retry {retries+1} for {curr_task}"}]
            }
        return {"status": "escalated", "audit_trail": [{"agent": "Recovery", "action": "Escalated to Human"}]}