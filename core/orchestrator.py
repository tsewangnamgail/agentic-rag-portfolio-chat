from core.agent.agent_executor import run_agent


class Orchestrator:
    def run(self, user_input: str) -> str:
        return run_agent(user_input)
