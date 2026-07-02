from base_agent import BaseAgent


class TaskAgent(BaseAgent):
    SYSTEM_PROMPT = """
Extrae todas las tareas mencionadas en la reunión.

Devuelve SOLO JSON válido con este formato:

[
  {
    "responsable": "",
    "tarea": "",
    "fecha": ""
  }
]

No agregues texto adicional.
"""