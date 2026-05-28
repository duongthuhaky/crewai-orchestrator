"""CrewAI Orchestrator — starter scaffold."""

from datetime import datetime


def run_agent(task: str) -> str:
    return f"[CrewAI Orchestrator] task accepted: {task}"


if __name__ == '__main__':
    now = datetime.utcnow().isoformat()
    print(f"CrewAI Orchestrator started at {now}Z")
    print(run_agent('demo'))
