"""Safe local example of project-isolated agent task routing."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    project: str
    kind: str
    description: str


@dataclass(frozen=True)
class Agent:
    name: str
    permitted_kinds: frozenset[str]

    def handle(self, task: Task) -> str:
        if task.kind not in self.permitted_kinds:
            raise PermissionError("Task type not permitted for this agent")
        return f"{self.name}: queued {task.kind} for {task.project}"


class Router:
    def __init__(self, agents: list[Agent]):
        self.agents = agents

    def route(self, task: Task) -> str:
        for agent in self.agents:
            if task.kind in agent.permitted_kinds:
                return agent.handle(task)
        raise ValueError(f"No agent available for task kind: {task.kind}")


if __name__ == "__main__":
    router = Router([
        Agent("content-agent", frozenset({"content"})),
        Agent("analytics-agent", frozenset({"analytics"})),
        Agent("operations-agent", frozenset({"operations"})),
    ])
    examples = [
        Task("example-project-a", "content", "Draft a campaign outline"),
        Task("example-project-b", "analytics", "Summarize generic KPIs"),
        Task("example-project-c", "operations", "Review a sample checklist"),
    ]
    for task in examples:
        print(router.route(task))
