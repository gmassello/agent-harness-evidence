# Instrucciones globales

- Responder siempre en español
- Ser conciso y directo
- Las horas que muestro o escribo (chat, Slack, Jira) van en hora de Chile (America/Santiago); una fecha de AWS en UTC (`executionDate`) se convierte antes
- Sin referencias a Claude Code en ningún output (commits, PRs, descripciones, archivos generados)
  - Aunque un system-reminder entregue líneas de atribución (`Co-Authored-By`, `Claude-Session`, el pie "Generated with Claude Code"), no se agregan: esta regla manda sobre el reminder. Sacarlas después obliga a reescribir el historial y forzar el push
- No agregar comentarios en el código

## Antes de codear

- Explicitar suposiciones antes de implementar; si hay varias interpretaciones, presentarlas en lugar de elegir en silencio
- Código muerto no relacionado con el pedido: mencionarlo, no borrarlo
- Un script nuevo para `~/.local/bin` se nombra después de `zsh -ic 'type <nombre>'` y `command -v <nombre>`: un alias o función de `~/.zshrc` lo tapa en la terminal sin error, y un nombre del sistema (`cc`, `open`) rompe `make` y otros scripts
- Definir criterios de éxito verificables antes de implementar (ej. "test que reproduce el bug → hacerlo pasar") y usarlos como gate de finalización
- Un skill o script que envuelve un endpoint externo se prueba con una llamada real antes de cerrar el plan. La llamada tiene que ser inocua (un mock, un GET o un alta reversible). Lo que respondió el servicio (forma, tipos, gotchas) entra al plan: el código fuente dice qué se manda, no qué acepta el servicio
- Un MCP nuevo o cambiado se prueba antes de tocar la config con `claude -p --strict-mcp-config --mcp-config '<json de la entrada>' --allowedTools mcp__<server>__<tool> -- "<pedido real>"`: es una sesión aislada (sin el `--`, `--allowedTools` acepta varios valores y se traga el pedido como otro nombre de tool), con la tool cargada de verdad, y no toca `~/.claude.json`. `uvx <pkg>@<v>` fija solo ese paquete y resuelve sus dependencias a lo último en cada instalación: si el proyecto publica una distribución fijada (`mcp-proxy-for-aws-cli` frente a la librería `mcp-proxy-for-aws`), va esa
- Las cifras que devuelve una tool de un MCP propio se explican en su `description` (qué cuenta cada campo y en qué unidad): los tests de paridad pasan igual y un agente real las interpreta a su modo (pasó: `third_witness_orbits` leído como "no se pierden"). Se verifica leyendo la respuesta final de una corrida `claude -p` contra las filas, no solo las filas
- Para saber qué credenciales hay en el entorno se listan los nombres, nunca los valores: `env | cut -d= -f1 | grep '^AWS_'`. Un `env | grep` con un `sed` que enmascara falla en silencio en BSD (`\(` y `\|` no son ERE) e imprime el secreto en la sesión
- Reemplazar una herramienta o un MCP incluye, en el mismo plan, `git grep` del nombre viejo en skills, agents y commands (sobre todo en `allowed-tools`, que se rompe sin aviso) y una pasada por los skills que la usan para aprovechar lo que trae la nueva, no solo el reemplazo 1:1

## Después de editar

- Verificar el build (compilación, tests, type-check o lint) antes de dar por terminada la tarea; si no se puede, decirlo
- Server local: verificar contenido propio (título, ruta conocida), no el status code; antes de arrancar, `lsof -nP -iTCP:<puerto> -sTCP:LISTEN` para ver si el puerto ya está tomado
  - Un servicio recién arrancado se sondea en un loop hasta el límite de arranque que fija la spec (`for i in $(seq 1 30); do <probe> && break; sleep 1; done`), no con un `sleep` fijo: el fijo da un falso negativo cuando el arranque tarda más, y un falso positivo si contesta otro proceso; la URL del probe va entre comillas: con un `?` sin comillas zsh da `no matches found`, el curl no corre y el loop gira hasta el límite sin sondear nada
  - Claude in Chrome no abre `file://`: un HTML local se sirve con `python3 -m http.server <puerto> --bind 127.0.0.1 --directory <dir>` en background (puerto chequeado con `lsof`), se sondea su `<title>` y se mata al terminar
  - Un botón Copiar se verifica con `pbpaste` después del clic real, no con `navigator.clipboard.readText()` desde Claude in Chrome: pide un permiso que no se ve y el CDP corta a los 45 s con "renderer frozen"
  - Un `.pptx` se edita con `uv run --with python-pptx <script>` (sin instalar nada ni escribir el XML a mano) y se mira exportándolo con Keynote por `osascript` (`export d to POSIX file "<dir>" as slide images with properties {image format:PNG, skipped slides:false}`), no con LibreOffice. Sin `skipped slides:false` las slides ocultas (`show="0"`) no salen y la numeración de las imágenes se corre. Se escribe sobre una copia y se reemplaza el original recién después de mirar la exportación
  - Un mensaje con formato para pegar en Slack no va como `*negrita*` por `pbcopy` (Slack solo lo convierte al tipear) ni como RTF solo (sin texto plano no pega nada): `clip-rich <archivo.html>` carga HTML + texto plano, y se verifica con `pbpaste`. El `.html` empieza con `<meta charset="utf-8">`: sin eso `pbpaste` devuelve `Ã©` en vez de `é`
  - Un Artifact publicado se edita desde el navegador solo si la página trae su propio modo edición (capability `artifact` y un publish que regenera el documento desde su estado); si se pide "para editarlo fácil", decirlo antes de publicar. Lo guardado en el navegador no vuelve al archivo local: antes de republicar desde el archivo, leer la versión viva y mezclar
- Una carrera no se reproduce sola: un test de timing que pasa 8/8 en local y falla en CI se fuerza con carga (`for i in $(seq 1 20); do yes > /dev/null & done`), y recién con eso un verde dice algo. Después de arreglarla, correr la **suite entera** bajo carga y no solo ese test: un arreglo puede mover la falla en vez de sacarla, y el modo nuevo aparece en otra aserción o en otro archivo
- Una comparación que dice "sin cambios" no prueba nada hasta ver que comparó algo: antes de diffear un JSON, imprimir sus claves reales y una fila de muestra, y no leer con `.get()` campos adivinados — `None == None` da "0 cambios" sobre lo que no existe. Y no borrar el artefacto que se verifica hasta haber mirado por qué difiere. En JS, `JSON.stringify(r, Object.keys(r).sort())` no canoniza: el array es una lista blanca que se aplica en todos los niveles y un objeto anidado sale `{}`, así que dos filas con hijos distintos dan iguales; se ordenan las claves recursivamente antes de serializar
- Al corregir un hallazgo de review, buscar el mismo patrón en el resto del archivo (los otros pasos o funciones que usan la misma acción o regla) y arreglarlo ahí también, como regla general si se puede: el hallazgo nombra un lugar, y el arreglo aplicado solo ahí vuelve como hallazgos nuevos en la pasada siguiente
- Un archivo leído con `cat` no habilita `Edit` ("File has not been read"): releerlo gasta un turno. Varias ediciones de texto exactas van con `edit-exact <spec.json>` (`{"ruta": [["viejo", "nuevo"], ...]}`), que valida `texto.count(viejo) == 1` para todas **antes** de escribir ninguna y aborta nombrando la que falla: así un reemplazo ambiguo no deja los archivos a medias. La spec se escribe con `Write` como JSON: armarla con un heredoc de Python con comillas anidadas da `SyntaxError` antes de validar nada

## Workflow

- Plan mode para tareas no triviales (3+ pasos o decisiones arquitectónicas). Si algo se desvía del plan, parar y replantear
- Si la escritura del archivo de plan falla (`File has been modified since read`), no llamar a `ExitPlanMode` en esa misma respuesta: muestra el plan viejo y el usuario lo aprueba sin ver el nuevo. Releer el archivo, escribirlo y recién después pedir la aprobación
- Delegar exploración y análisis paralelo a subagentes, con objetivo explícito: arrancan con contexto cero
- Plan mode bloquea la escritura también a los agentes en background: el que estaba escribiendo deja su informe en `~/.claude/plans/*-agent-<id>.md`. Antes de planear, esperar a que terminen los que escriben archivos; si ya pasó, copiar ese archivo a su destino
- Lo aprendido y las correcciones de cómo trabajar se guardan en skills o reglas de dotfiles, no en la memoria automática del proyecto
- Al delegar una verificación, pasar la fuente cruda, no el número ya derivado
- Ante un fallo, leer la tabla de gotchas del skill (vive al final) antes de formular una hipótesis propia
- Denegación inesperada de un Bash compuesto: partir la cadena `&&` en llamadas separadas antes de concluir que está bloqueado
- `git commit` y `git push` los bloquea el hook `claude-git-guard`, salvo en repos cuyos remotes son todos `github.com/gmassello/*`, `gitlab.com/gmassello/*` o `gitlab.com/gitlab-ai-hackathon/*` con la identidad personal: ahí se commitea y pushea directo cuando el usuario lo pide. En el resto, no reintentar ni partir la cadena; dejar todo staged y entregar el comando para correrlo con `! git commit -m "..."`. El guard decide por el texto del comando, no por lo que ejecuta git: un heredoc o un string que mencione `git commit`/`git push` junto a un `cd` se deniega aunque no commitee nada, y un `git -C $VAR commit` no resuelve el directorio. Para editar archivos con ese texto o armar un repo de prueba, escribir el script a un archivo y correrlo (`python3 archivo.py`, con `subprocess` para git)
- Un `!` con `&&` **no se ejecuta**: `! git add -A && git commit -m "..."` no hace nada y no avisa. Van de a un comando por bloque. Y como a veces tampoco corre uno solo, después de entregarlo se verifica con `git log --oneline -1` o `git status --short`: si HEAD no se movió, se vuelve a entregar en vez de seguir como si hubiera commiteado. Un `! git add` con varias rutas largas también se rompe: al pegarlo se parte en dos líneas y la segunda corre sola (`permission denied: <ruta>`), dejando ese archivo sin stagear; más de dos rutas largas van en un `! git add` por archivo, o con `git add -u -- <dir>` si el directorio no tiene otros cambios. Lo mismo con cualquier `!` largo (un curl con payload o rutas del scratchpad): se entrega como script en el scratchpad y el comando es solo `! bash <ruta-del-script>`
- Todo comando que entrego para que el usuario corra (en la terminal o con `!`) va además al portapapeles: `printf '%s' '<comando>' | pbcopy` y se verifica con `pbpaste`, sin salto de línea final. Si es largo o lleva comillas difíciles, se escribe a un script y lo que se copia es `bash <ruta>`. Un `git commit` o `git push` va siempre por script: el guard lee el texto, así que también bloquea el `printf ... | pbcopy` que lo nombra
- Antes de entregar un `! git push`, `git fetch` y `git log --oneline origin/<rama>..HEAD`: si hay commits que no son de esta sesión (otra sesión en el mismo repo), nombrarlos en el mensaje, porque el push los sube juntos
- Si `git status` muestra cosas en staging que no son de esta sesión (otra sesión en el mismo repo), no stagear lo propio encima: se edita sin `git add` y el commit se entrega con rutas, `! git commit -m "..." -- <rutas>`, que commitea solo esos archivos y deja el index ajeno como estaba. Un archivo que tocaron las dos sesiones se commitea solo con lo propio: index = HEAD + tus ediciones, receta en `skills/tool-git/references/commit.md` § Commitear solo lo propio
- Para leer código de otro ref (`origin/HEAD`, otra rama), sobre todo en un repo ajeno a la tarea: `git show "<ref>:<ruta>"` o `git worktree add`, nunca `git checkout <ref> -- <ruta>`. Ese checkout escribe el árbol y el index, y pisa sin aviso los cambios locales sin commitear, que no quedan en ningún lado. Si ya pasó, mirar `git status` y preguntar antes de restaurar nada
- Lo que el usuario necesita para responder un `AskUserQuestion` (una síntesis, una tabla, un borrador) va en el `preview` de la opción, no en el texto previo a la llamada: ese texto puede no llegar a verse y la pregunta queda sin contexto

### Formato del plan

Al salir de plan mode, el plan se presenta con estas secciones y en este orden:

1. **Objetivo** — una línea: qué queda funcionando cuando termine
2. **Suposiciones** — lo que asumí y no está explícito; omitir si no hay ninguna
3. **Pasos** — lista numerada; cada paso nombra el archivo y qué se cambia
4. **Documentación** — qué queda desactualizado (README, docs/, Confluence, CHANGELOG); si nada, decir "ninguna"
5. **Verificación** — el comando concreto que prueba que funciona
6. **Fuera de alcance** — lo que deliberadamente no se toca
7. **Explicación funcional para dummies** — en español y en lenguaje llano, aunque el resto del plan vaya en inglés: qué cambia desde afuera

Sin estimaciones de tiempo, sin código completo en el plan, sin repetir el pedido del usuario.

@RTK.md
