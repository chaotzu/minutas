from ollama_client import ask_llm


class BaseAgent:
    SYSTEM_PROMPT = ""

    def run(self, transcript: str) -> str:
        prompt = f"""
{self.SYSTEM_PROMPT}

TRANSCRIPCIÓN:
{transcript}
"""
        return ask_llm(prompt)