import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
consolas = re.findall(r'^\s+(\S+) (\S+) "\$D/', (ROOT / "scripts/cc-personal").read_text(), re.M)
botones = [("Dashboard", "dashboard"), ("Refrescar", "refrescar")] + [(n, f"{m}: ¿algo nuevo?") for m, n in consolas if m != "orquestador"]

ACCIONES = {
    "whatsapp": [("Nuevos", "¿qué hay de nuevo en WhatsApp?"), ("Audios", "resumime los audios sin leer"), ("Responder", "armame respuestas para los no leídos")],
    "slack": [("Nuevos", "nuevos"), ("Menciones", "DMs y menciones sin responder"), ("Perfil", "perfil")],
    "discord": [("Nuevos", "nuevos"), ("Menciones", "menciones por server")],
    "gmail": [("Status", "status"), ("Acción", "qué mails piden acción")],
    "linkedin": [("Novedades", "¿qué hay en LinkedIn?"), ("Feed", "resumime el feed"), ("Recruiters", "mensajes de recruiters")],
    "hotmail": [("Revisar", "revisión de los últimos 7 días"), ("Última", "resumen de la última revisión")],
    "calendar": [("Hoy", "agenda de hoy"), ("Mañana", "agenda de mañana"), ("Semana", "agenda de la semana")],
    "reminders": [("Pendientes", "pendientes"), ("Vencidos", "vencidos y de hoy")],
    "news": [("Nuevas", "noticias nuevas"), ("Stack", "qué salió de mi stack"), ("Mercado", "dólar, UF y blue")],
    "hackathons": [("Scan", "scan completo"), ("Cierres", "cierres y pendientes de los próximos 7 días")],
}
DESCARTAR = ("Descartar", "olvidá lo propuesto sin confirmar; no borres nada")
for m in ("whatsapp", "slack", "gmail", "linkedin", "hotmail", "calendar", "reminders", "news"):
    ACCIONES[m].append(DESCARTAR)


def boton(i, n, titulo, texto):
    assert len(texto) <= 50, f"{titulo}: más de 50 caracteres, Claude Code lo toma como pegado y no lo envía"
    return {
        "class": "iTermStatusBarActionComponent",
        "configuration": {
            "knobs": {
                "action": {"title": titulo, "action": 12, "parameter": texto + "\r", "escaping": 0, "version": 2},
                "base: priority": n - i,
                "base: compression resistance": 1,
                "shared text color": {"Red Component": 1, "Green Component": 1, "Blue Component": 1, "Alpha Component": 1, "Color Space": "sRGB"},
            },
            "layout advanced configuration": {"remove empty components": False, "algorithm": 0},
        },
    }


def perfil(nombre, guid, lista):
    return {
        "Name": nombre,
        "Guid": guid,
        "Dynamic Profile Parent Name": "Claude Personal",
        "Title Components": 1,
        "Allow Title Setting": False,
        "Show Status Bar": True,
        "Status Bar Layout": {
            "components": [boton(i, len(lista), t, x) for i, (t, x) in enumerate(lista)],
            "advanced configuration": {"remove empty components": False, "algorithm": 0},
        },
    }


perfiles = {
    "Profiles": [
        {"Name": "Claude Personal", "Guid": "6E1C4A3B-2D7F-4C59-9B0E-CC0A11D0C0DE", "Dynamic Profile Parent Name": "Default", "Title Components": 1, "Allow Title Setting": False},
        perfil("Claude Orquestador", "6E1C4A3B-2D7F-4C59-9B0E-CC0A11D0C0DF", botones),
    ]
    + [perfil(f"Claude {n}", f"6E1C4A3B-2D7F-4C59-9B0E-CC0A11D0C{i:03X}", ACCIONES[m]) for i, (m, n) in enumerate(consolas) if m in ACCIONES]
}
(ROOT / "iterm2/claude-personal.json").write_text(json.dumps(perfiles, ensure_ascii=False, indent=1) + "\n")
print(len(perfiles["Profiles"]), "perfiles")
