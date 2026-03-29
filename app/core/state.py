from typing import Annotated, List, Dict, TypedDict
import operator

class WorkflowState(TypedDict):
    input_data: Dict
    plan: List[Dict]
    current_step: int
    # operator.add ensures results and logs are appended, not overwritten
    results: Annotated[List[Dict], operator.add]
    audit_trail: Annotated[List[Dict], operator.add]
    retry_count: Dict[str, int]
    status: str  # "active", "failed", "completed", "escalated"
    confidence_score: float