import json

from agents import SummaryAgent, AgreementAgent, TaskAgent


def load_transcript(path="transcript.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def save_output(summary, agreements, tasks):
    markdown = f"""
# Minuta de Reunión

## Resumen

{summary}

---

## Acuerdos

{agreements}

---

## Tareas

"""

    try:
        tasks_json = json.loads(tasks)

        markdown += "| Responsable | Tarea | Fecha |\n"
        markdown += "|-------------|--------|--------|\n"

        for t in tasks_json:
            markdown += f"| {t['responsable']} | {t['tarea']} | {t['fecha']} |\n"

    except Exception:
        markdown += tasks  # fallback si el JSON falla

    with open("output.md", "w", encoding="utf-8") as f:
        f.write(markdown)


def main():
    transcript = load_transcript()

    print(" Procesando resumen...")
    summary = SummaryAgent().run(transcript)

    print(" Extrayendo acuerdos...")
    agreements = AgreementAgent().run(transcript)

    print(" Extrayendo tareas...")
    tasks = TaskAgent().run(transcript)

    print(" Generando minuta...")
    save_output(summary, agreements, tasks)

    print(" Listo: output.md generado")


if __name__ == "__main__":
    main()