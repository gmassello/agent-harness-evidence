# RTK - Rust Token Killer

Proxy que reescribe cada Bash vía hook (`git status` → `rtk git status`) y filtra la salida para ahorrar tokens. Escape: `rtk proxy <cmd>` ejecuta el comando crudo.

## Gotchas del proxy

`grep -h` sobre varios archivos devuelve el help del proxy, y `find ... -not -path` falla en silencio.

En auto mode, un Bash reescrito por rtk en la misma respuesta que otra tool hace fallar a la otra con `gave no verdict ... changed by a hook`. No es una denegación: se repite la llamada sola en la respuesta siguiente, sin cambios. Lo que necesita clasificador (un MCP, una escritura) no va en paralelo con un Bash.

Los que siguen devuelven una respuesta **falsa sin avisar**, que es peor que fallar:

| Comando | Devuelve mal | Cómo leerlo |
|---|---|---|
| `aws ...` | el esquema del dato (`{ arn: string, ... }`) en vez de los valores | `rtk proxy aws ...` |
| `grep` con paréntesis en el patrón | 0 matches aunque la línea exista | patrón sin paréntesis, o `rtk proxy grep` |
| `grep` sobre varios archivos | `N matches in M files` en vez de las líneas | `rtk proxy grep ...` o python |
| `grep` sobre un archivo | la línea mutilada (clave o valor comidos) con el número de línea correcto | `rtk proxy sed -n 'Np'` |
| `gh pr diff` / `git diff` | truncados sin marca: lo que falta parece no existir | `rtk proxy gh pr diff`; cross-check: archivos del diff == `changedFiles` de `gh pr view` |
| `git diff > x.patch` | el resumen de rtk (`1 file changed`, `--- Changes ---`) en vez del patch, y `git apply` despues no tiene nada que aplicar | `rtk proxy git diff > x.patch`; la primera linea tiene que ser `diff --git` |
| `make` / `pytest` / `python3 -m unittest` | truncados; el marcador `... (N lines truncated)` queda dentro del `.log` si se redirige, y de unittest se pierde el `Ran N tests` / `OK` / `FAILED` final | `rtk proxy make test`; `rtk proxy python3 -m unittest ... > log 2>&1; echo $?` y `grep -E "^Ran \|^OK\|^FAILED\|^ERROR:\|^FAIL:" log` |
| `mvn` | retiene la salida hasta que termina (un `> log` queda en 0 bytes mientras corre) y después la trunca dentro del archivo: se pierden los `Test ... PASSED/FAILED` | `rtk proxy mvn ...`; si ya se perdió, el veredicto está en `target/**/testng-results.xml` y en `/tmp/allure-results` |
| `ls -l` | sin modo, owner ni fecha (`ruta 624B`) | `rtk proxy ls -l` |
| `diff` | `[ok] Files are identical` aunque los archivos difieren (visto con dos briefs que cambiaban una línea) | `rtk proxy diff` |
| `curl` / `git show` / `git log` en un pipe | bytes alterados (un `shasum` falso sobre un PDF idéntico) o salida recortada (`grep -c` contó 9 commits de 42) | `rtk proxy <cmd>`, o `git hash-object <archivo>` contra `git rev-parse <ref>:<path>` |
| `<cli> ls` (ej. `it2 ls` dentro de `$(...)`) | `Error: 2 unexpected arguments: 'rtk', 'ls'`: reescribe el subcomando como `rtk ls` | el subcomando largo (`it2 session list`) o `rtk proxy` |
| `npm run lint` / `npm test` | `ESLint output (JSON parse failed: EOF ...)` en vez de la salida de `node --check`, y el `tail` de `npm test` vacio; el exit code si es el real | `rtk proxy npm run lint > log; echo $?` y `grep -E "^. (pass\|fail)"` sobre el log de `rtk proxy npm test` |

