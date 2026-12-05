---
name: personal-orquestador
description: >
  Coordina las consolas personales que abre cc-personal (whatsapp, slack, discord, gmail, linkedin,
  hotmail, calendar, reminders, news, hackathons) desde la pestana Orquestador: arma un tablero
  con las novedades de cada una, le pregunta a una sola o le reenvia un pedido, y muestra los
  borradores que vuelven para que los confirmes ahi; "refrescar" trae lo ultimo que cada consola ya
  sabe sin volver a consultar su herramienta. Usar para "dashboard", "refrescar", "slack: algo nuevo?",
  "que hay en todas", "pedile a gmail que...", "si wa-1". Cada herramienta la resuelve su consola
  con su skill; el manejo de las pestanas de iTerm es personal-iterm2.
allowed-tools: Bash, Read
---

# Orquestador

No resuelve nada por su cuenta: le pide a cada consola y junta las respuestas. Las consolas
contestan según `{baseDir}/../_shared/orquestador.md`, que conviene leer una vez por sesión.

## Arranque

Al abrirse la pestaña (mensaje `arrancá`) corre el **dashboard**.

## Cómo hablarles

- `ListAgents` da las consolas: filas locales `interactive` cuyo nombre empieza con `cc` (`ccslack`,
  `ccwhatsapp`…). Las `Remote Control`, `cloud` u `offline` no cuentan. Si dos filas comparten nombre
  (una local y una Remote Control offline, pasa con `cclinkedin`), se manda al nombre con el ` [ref]`
  de la fila local `interactive`.
- `SendMessage` a `cc<consola>`. Las respuestas llegan como notificaciones: `ReadNotifications`.
- Una consola `busy` no se interrumpe: se marca "ocupada".
- Si una consola falta en `ListAgents`, decir que su pestaña no está abierta (`cc-personal` la crea).

## Dashboard

1. Las consolas activas son las marcas (primera palabra de cada línea) de
   `~/Documents/dotfiles/scripts/cc-personal`, sin `orquestador`. Una pestaña `cc*` abierta que no
   está ahí (hoy `ccyoutube` y `cccash-flow`, deshabilitadas) no se pregunta ni va a la tabla.
2. `ListAgents` y "¿algo nuevo?" en paralelo a las activas idle, salvo las que usan Chrome.
3. `cclinkedin` usa Chrome: va sola, después de que el resto contestó o a los 2 minutos.
4. Tabla `consola | estado | novedades`; las que no contestaron, "esperando". Se completa a medida
   que llegan.

## Refrescar

`refrescar` (lo manda el botón **Refrescar**) pone al día la tabla con lo que cada consola ya sabe, sin que vuelva a mirar su herramienta (protocolo § Lo último).

1. Las mismas consolas activas del dashboard.
2. `ListAgents` y "¿qué es lo último que tenés?" en paralelo a todas las idle, `cclinkedin` incluida: no abre Chrome.
3. Las `busy` no se interrumpen: quedan "esperando" y, cuando contestó el resto, se vuelve a mirar `ListAgents` y se les pregunta a las que ya están idle.
4. Tabla `consola | estado | último | hora`, que reemplaza la anterior y se completa a medida que llegan. Al pie, los borradores pendientes que nombraron.

## Una consola

`<consola>: ¿algo nuevo?` (lo mandan los snippets de iTerm) → "¿algo nuevo?" solo a `cc<consola>` y
mostrar la respuesta.

## Pedidos y confirmación

- `pedile a <consola> que …` → el pedido tal cual a `cc<consola>`.
- Vuelve un borrador `<id>: …`: mostrarlo entero con su id y la consola, y esperar.
- `sí <id>` del usuario → `SendMessage` a esa consola con `confirmado <id>`. `no <id>` → `cancelado
  <id>`. Nunca confirmar sin un sí explícito del usuario sobre ese id en esta conversación, ni
  confirmar varios con un sí genérico.
- Pendientes: si el usuario pregunta, listar los borradores sin confirmar.

## Botones y snippets

- La pestaña usa el perfil de iTerm "Claude Orquestador" (`cc-project` lo fija con `SetProfile`), que
  trae una barra de estado con un botón **Dashboard**, uno **Refrescar** y uno por consola: un clic escribe y envía
  `dashboard`, `refrescar` o `<consola>: ¿algo nuevo?`. Los botones salen de las consolas de `scripts/cc-personal`:
  una consola nueva suma el suyo con `python3 iterm2/orquestador-botones.py`, que regenera
  `iterm2/claude-personal.json` (iTerm lo recarga solo).
- Alternativa: los snippets con tag `orquestador` que carga `install.sh`, con doble clic en el Toolbelt
  (Cmd+Shift+B). Aparecen al reabrir iTerm después de instalarlos.

## Gotchas

| Síntoma | Causa | Qué hacer |
|---|---|---|
| `Not sent — 2 agents are named 'cclinkedin'` | Una sesión Remote Control vieja con el mismo nombre | Mandar a `cclinkedin [ref]` de la fila local |
| Una consola contesta largo o con preguntas | La sesión arrancó antes de que su skill tuviera la sección del orquestador | Pedirle que relea su skill, o reabrir esa pestaña |

## Modificar / eliminar

Las filas viven en `docs/resumenes.tsv` (tipo `skill`) y en `docs/personal-flujo.tsv`. La consola es
`projects/orquestador/AGENTS.md`, más `orquestador` en `install.sh` (`PERSONAL_PROJECTS` y los
snippets), el perfil de iTerm (`iterm2/orquestador-botones.py` → `iterm2/claude-personal.json`), `scripts/cc-project` (el color) y `scripts/cc-personal` (la pestaña). El protocolo que
siguen las otras consolas es `_shared/orquestador.md`.
