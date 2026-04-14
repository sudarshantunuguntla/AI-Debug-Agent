from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Request Schema
class LogRequest(BaseModel):
    log: str


# TOOLS (Actions)
def retry_api():
    return {"status": "success", "message": "API retried successfully"}

def alert_team():
    return {"status": "alert_sent", "message": "Team has been notified"}

def no_action():
    return {"status": "no_action", "message": "No action needed"}


# FAKE AGENT (Rule-based brain)
def analyze_log(log: str):
    log = log.lower()

    if "timeout" in log:
        return {
            "root_cause": "Timeout issue",
            "severity": "high",
            "action": "retry_api"
        }

    elif "nullpointer" in log or "null" in log:
        return {
            "root_cause": "Null reference error",
            "severity": "medium",
            "action": "alert_team"
        }

    else:
        return {
            "root_cause": "Unknown issue",
            "severity": "low",
            "action": "no_action"
        }

# AGENT EXECUTION
def execute_action(action: str):
    if action == "retry_api":
        return retry_api()
    elif action == "alert_team":
        return alert_team()
    else:
        return no_action()


# API ENDPOINT
@app.post("/analyze")
def analyze(request: LogRequest):
    agent_decision = analyze_log(request.log)
    action_result = execute_action(agent_decision["action"])

    return {
        "analysis": agent_decision,
        "execution": action_result
    }