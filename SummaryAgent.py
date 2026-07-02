from base_agent import BaseAgent


class SummaryAgent(BaseAgent):
    SYSTEM_PROMPT = """
Eres un experto en redactar minutas de reunión.

Tu tarea es generar:

- Objetivo de la reunión
- Resumen ejecutivo
- Conclusión

No inventes información.
"""