---
name: learnings
description: "Revisa lo aprendido en esta sesion y propone donde guardarlo en dotfiles, y que pieza nueva conviene crear (skill, agente, command, hook, script, MCP) a partir de lo que se repite entre sesiones. Usar al cerrar una sesion larga, antes de una compactacion o con \"que aprendimos\", \"guardalo para la proxima\", \"que skill nos falta\". Un dato suelto que vale solo en esta maquina se guarda directo en la memoria automatica, sin este skill."
argument-hint: "[tema para acotar]"
---

Cosecha lo aprendido en esta sesión hacia `~/Documents/dotfiles`, para que la próxima sesión arranque
sabiéndolo, y propone las piezas que faltan.

Si `$ARGUMENTS` trae un tema, acotá el análisis a eso. Si viene vacío, mirá toda la sesión.

## Paso 0: Leer la sesión

La fuente es el transcript en disco, no solo el contexto: después de una compactación, la parte vieja
está solo ahí.

```bash
python3 {baseDir}/scripts/senales.py                # sesion mas reciente del cwd
python3 {baseDir}/scripts/senales.py <ruta.jsonl>   # otra sesion
```

Lista los pedidos del usuario, sus respuestas a preguntas, las llamadas que denegó (con lo que dijo),
los errores de herramientas y si la sesión se compactó. Cada candidato sale de ahí con evidencia, no de
memoria.

Sin transcript (Antigravity, o el script dice "sin transcript"), trabajá con el contexto y decilo
en una línea; no rellenes lo que no está.

## Paso 1: Qué cuenta como aprendizaje

**Entra:**

- Algo que costó descubrir y no estaba escrito: un gotcha, un falso negativo, una herramienta que
  devuelve una respuesta falsa sin avisar, un orden de pasos que evita un callejón. En el informe, un
  error de herramienta seguido de un reintento distinto.
- Una corrección del usuario que cambia cómo trabajar de acá en adelante, no solo en esta tarea. En el
  informe, una llamada denegada con comentario o una respuesta "Other".
- Un skill que existía y no se activó cuando correspondía, o que se activó de más.

**No entra:** lo que no cambia una decisión futura: lo ya escrito en el repo (se prueba en el Paso 2,
no de memoria), lo irrepetible de esta sesión (un PR, un path, una rama), lo que el código o `git log`
cuentan solos, lo que se lee gratis al abrir el archivo, y las preferencias de tono o formato.

El resultado normal de este filtro es **cero o uno**. Una lista de cinco casi siempre es una lista
inflada. Las piezas nuevas no pasan por este filtro: tienen el suyo en el Paso 3.

## Paso 2: Verificar contra el repo

Por cada candidato, buscar antes de proponerlo, en todo el repo y no solo en los `.md`:

```bash
git -C ~/Documents/dotfiles grep -n -i "<termino>" -- ':!*.html'
```

El que ya está documentado se descarta, y se dice que se descartó y dónde estaba: sirve de prueba de
que el filtro corrió de verdad.

Caso aparte: si el conocimiento **ya estaba en un skill pero el skill no se activó**, el arreglo no es
agregar contenido sino tocar la `description`, que es lo único que se carga en toda sesión. Proponé la
frase de trigger que faltaba, no una sección nueva.

## Paso 3: Piezas nuevas

Corre siempre, haya o no aprendizajes. Mirá la repetición entre sesiones del mismo proyecto:

```bash
python3 {baseDir}/scripts/senales.py --ultimas 10
```

Cuenta comandos Bash (dos primeras palabras), skills invocados y encadenados, y comandos `/x`
tipeados, con en cuántas sesiones aparece cada uno. Cruzalo con los pedidos del Paso 0:

| Señal | Pieza |
|---|---|
| Un flujo de 3+ pasos reconstruido desde cero que va a volver (otra suite, otro PR, otro repo) | skill |
| La misma herramienta manejada con recetas propias en dos skills, o en ninguno | `tool-<herramienta>` |
| Un análisis largo delegado que vuelve con un veredicto, o que ensucia el contexto con lecturas | agent |
| El usuario pidió lo mismo con distintas palabras, o encadenó a mano los mismos skills | command |
| Una regla que se rompió aunque estaba escrita, o un paso que solo sirve si corre siempre | hook |
| Un one-liner de shell copiado o reescrito varias veces | script |
| Acceso a un sistema externo hecho a mano con curl o la CLI una y otra vez | MCP |
| Un artefacto que un skill escribe y ninguno lee (la columna "Lo lee" de `<grupo>.html` dice *nadie*) | ninguna: es una pieza **desconectada**, y el arreglo es sumar ese archivo a la columna `lee` del skill que deberia consumirlo. Un entregable final (`README.md`, `ci.yml`, la ficha) es huerfano legitimo |

Se propone una pieza cuando su señal aparece en **2+ sesiones o 3+ veces en una**. Lo genérico
(`sed -n`, `git add`, `python3 -`) no es señal: mirá qué hacía ese comando, no su nombre. La pieza pasa
el grep del Paso 2 (puede existir con otro nombre) y lo que se pierde por no crearla tiene que ser
concreto: qué se va a reconstruir la próxima vez.

Ante la duda entre skill nuevo y sección en uno existente, gana el existente: un skill de más compite
por activarse con todos los que ya hay.

## Paso 4: Elegir destino

| Lo aprendido | Dónde va |
|---|---|
| Know-how de un dominio, con pasos repetibles y triggers claros | skill nuevo: `claude-code/skills/<prefijo>-<verbo>-<objeto>/SKILL.md` |
| Un caso que un skill existente no contemplaba | fila en su `## Gotchas`, o sección nueva si es un paso del flujo |
| Gotcha de una herramienta puntual (git, gh, Chrome, Maven, adb…) | `## Gotchas` de `tool-<herramienta>` |
| Detalle que engordaría el SKILL.md | `references/<tema>.md` del skill + puntero `{baseDir}/references/<tema>.md` |
| Lo mismo que ya repiten dos o más skills | `skills/_shared/<tema>.md`, referenciado con `{baseDir}/../_shared/<tema>.md` |
| Criterio de juicio que se delega entero y vuelve con un veredicto | agent en `claude-code/agents/` |
| Regla de cómo trabajar, transversal a todo proyecto | `claude-code/CLAUDE.md` |
| Herramienta que miente o gotcha del proxy | `claude-code/RTK.md` |
| Vale para un repo solo | `projects/<nombre>/CLAUDE.md` |
| Vale solo en esta máquina o este directorio | un skill o regla de dotfiles; en el repo de trabajo, siempre un skill `work-automation-*`. La memoria automática del proyecto no se usa |
| Flujo que conviene invocar con un slash | `claude-code/commands/` |
| Algo que tiene que pasar siempre, sin depender de que el modelo se acuerde (bloquear, avisar, reescribir) | hook: script en `scripts/` + registro en `claude-code/settings.json` |
| Comando de shell que se armó a mano más de una vez | script en `scripts/` (se linkea a `~/.local/bin/`) |
| Acceso a un sistema externo que se hizo a mano con curl o la CLI una y otra vez | MCP en `claude-code/mcp.json` |

Prefijos de skill en uso: `work-automation-*` (trabajo), `personal-*` (proyectos propios), `hackathon-*`
(entregas con deadline), `portal-*` y `tool-*` (manejo de una herramienta). Un skill nuevo entra en uno
de esos o justifica por qué abre uno.

## Paso 5: Proponer y esperar

Cada candidato, aprendizaje o pieza nueva, se explica primero **en simple**: dos o tres oraciones en
español llano, sin jerga, que digan qué pasó, qué cambia la próxima vez y qué se gana. Un término
técnico que no se puede evitar va con su explicación entre paréntesis. Después, las líneas técnicas:

1. **En simple:** las dos o tres oraciones.
2. **Dónde va:** el archivo concreto.
3. **Por qué no estaba:** el grep del Paso 2 y su resultado; para una pieza nueva, también los conteos
   del Paso 3.
4. **El texto propuesto:** las líneas que se agregan, no el archivo entero. Para una pieza nueva, el
   tipo, el `name`, la `description` (con el "Para X va Y" contra el vecino) y los títulos de sus
   secciones.

Ordenados por valor, el más útil primero. La elección va por `AskUserQuestion` con `multiSelect`:
`label` y `description` de cada opción en llano, y las cuatro líneas en el `preview`, no en el texto
previo a la llamada (ese texto puede no verse).

Hasta acá no se escribió ni un archivo.

## Paso 6: Aplicar lo aprobado

Las convenciones del repo están en `~/Documents/dotfiles/CLAUDE.md` § Convenciones: leerlas antes de
escribir. Las que no están ahí:

- El `name` del frontmatter es idéntico al nombre del directorio. Skills sin tildes; agents y commands
  con tildes y voseo.
- La clave de herramientas se llama `allowed-tools` en skills y `tools` en agents.
- El cierre habitual de un SKILL.md es `## Verificar` → `## Gotchas` (tabla `| Trampa | Regla |`) →
  `## Modificar / eliminar`.

Una pieza nueva suma su fila en `docs/resumenes.tsv` y, si es un skill de un grupo con página de
flujo, en `docs/<grupo>-flujo.tsv` (§ Convenciones). Un hook se registra en `claude-code/settings.json`;
un MCP se registra corriendo `install.sh`.

Si el cambio toca `README.md`, `CLAUDE.md` o agrega un archivo nuevo al repo, actualizá también
`docs/CHANGELOG.md` en el mismo paso.

## Verificar

- Las páginas generadas: `python3 .githooks/build-catalog.py` y `python3 .githooks/build-flujo.py
  --root <copia>` sin error (o el pre-commit al commitear), con la pieza nueva en su página.
- Un skill con script: su self-check (`--self-test` o el `__main__` con asserts).

## Gotchas

| Trampa | Regla |
|---|---|
| `grep -r` sobre varios archivos pasa por rtk y devuelve "N matches in M files": parece que no está documentado | `git grep -n` o `rtk proxy grep`, nunca un "no está" sin ver las líneas |
| El transcript más reciente del cwd es de otra sesión abierta en el mismo directorio | Mirar que los pedidos del informe sean los de esta conversación; si no, pasar la ruta del `.jsonl` |
| El informe muestra un error y su arreglo como dos cosas distintas | El aprendizaje es el par: qué falló y qué lo destrabó |
| Una pieza nueva propuesta solo porque un comando genérico (`sed`, `git`) se repite | La señal es la tarea que se repite, no la herramienta |

## Reglas

- Si no hay nada que valga la pena, decilo en una línea y terminá. Es el resultado esperado de la
  mayoría de las sesiones y no es un fracaso del skill.
- Ningún "esto no estaba cubierto" se afirma de memoria: cada uno viene con el grep que lo respalda.
- No reescribir ni reordenar lo que ya está en el archivo destino; solo agregar lo nuevo donde
  corresponde.

## Modificar / eliminar

El hook `scripts/claude-learnings-guard` ofrece `/learnings` cerca de la compactación: renombrar el
skill obliga a cambiar su texto. La fila vive en `docs/resumenes.tsv` (tipo `skill`) y en
`docs/personal-flujo.tsv`.
