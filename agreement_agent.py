from base_agent import BaseAgent


class AgreementAgent(BaseAgent):
    SYSTEM_PROMPT = """
Extrae únicamente los acuerdos tomados en la reunión.

Reglas:
- Usa viñetas
- No agregues explicaciones
- Si no hay acuerdos, responde: "No se detectaron acuerdos."
"""