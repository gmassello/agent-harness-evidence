import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
consolas = re.findall(r'^\s+(\S+) (\S+) "\$D/', (ROOT / "scripts/cc-personal").read_text(), re.M)
# Sent texts are what the consoles receive and stay in Spanish; "refrescar" ("refresh") and "¿algo nuevo?" ("anything new?") are protocol phrases
botones = [("Dashboard", "dashboard"), ("Refresh", "refrescar")] + [(n, f"{m}: ¿algo nuevo?") for m, n in consolas if m != "orquestador"]

ACCIONES = {
    "whatsapp": [("New", "¿qué hay de nuevo en WhatsApp?"), ("Audio", "resumime los audios sin leer"), ("Reply", "armame respuestas para los no leídos")],  # "what's new in WhatsApp?", "summarize unread audio messages", "draft replies to the unread ones"
    "slack": [("New", "nuevos"), ("Mentions", "DMs y menciones sin responder"), ("Profile", "perfil")],  # "new", "unanswered DMs and mentions", "profile"
    "discord": [("New", "nuevos"), ("Mentions", "menciones por server")],  # "new", "mentions per server"
    "gmail": [("Status", "status"), ("Action", "qué mails piden acción")],  # "status", "which emails need action"
    "linkedin": [("Updates", "¿qué hay en LinkedIn?"), ("Feed", "resumime el feed"), ("Recruiters", "mensajes de recruiters")],  # "what's on LinkedIn?", "summarize the feed", "messages from recruiters"
    "hotmail": [("Review", "revisión de los últimos 7 días"), ("Latest", "resumen de la última revisión")],  # "review of the last 7 days", "summary of the latest review"
    "calendar": [("Today", "agenda de hoy"), ("Tomorrow", "agenda de mañana"), ("Week", "agenda de la semana")],  # "today's agenda", "tomorrow's agenda", "this week's agenda"
    "reminders": [("Pending", "pendientes"), ("Overdue", "vencidos y de hoy")],  # "pending", "overdue and due today"
    "news": [("New", "noticias nuevas"), ("Stack", "qué salió de mi stack"), ("Market", "dólar, UF y blue")],  # "new headlines", "what shipped in my stack", "dollar, UF and blue-market rate"
    "hackathons": [("Scan", "scan completo"), ("Deadlines", "cierres y pendientes de los próximos 7 días")],  # "full scan", "deadlines and pending items for the next 7 days"
}
DESCARTAR = ("Discard", "olvidá lo propuesto sin confirmar; no borres nada")  # "forget the unconfirmed proposals; don't delete anything"
for m in ("whatsapp", "slack", "gmail", "linkedin", "hotmail", "calendar", "reminders", "news"):
    ACCIONES[m].append(DESCARTAR)


def boton(i, n, titulo, texto):
    assert len(texto) <= 50, f"{titulo}: more than 50 characters, Claude Code treats it as a paste and does not send it"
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
print(len(perfiles["Profiles"]), "profiles")
