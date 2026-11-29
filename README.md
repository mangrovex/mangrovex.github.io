# mangrovex.github.io

Sitio personal de Manuel Vega y catálogo de sus repositorios en GitHub.

## Catálogo

La Action **Sincronizar proyectos** actualiza `data/projects.json` cada 15 minutos,
manual o automáticamente al cambiar la configuración. Consulta GitHub con el
secreto `GH_PAT`, que necesita acceso de lectura a los metadatos de los
repositorios públicos y privados de la cuenta.

Los repositorios públicos tienen una tarjeta; los privados aparecen únicamente
si su nombre figura en `private_allowlist` de `data/projects.yml`. Los privados
autorizados solo incluyen nombre y descripción, sin enlace ni otros metadatos.
La lista inicial conserva los privados cuya publicación ya fue autorizada.
Para autorizar uno nuevo, añade su nombre exacto a la lista y publica el cambio;
para retirarlo, elimina su entrada. Los conteos incluyen solo repositorios
publicados. GitHub no ofrece un evento de creación de repositorio para este
workflow: la ejecución programada lo detecta normalmente en unos 15 minutos,
aunque GitHub puede retrasar o cancelar ejecuciones programadas. También se
puede ejecutar manualmente. Las iniciativas Cognira ya publicadas permanecen destacadas.
Si falta el secreto o falla la consulta, la sincronización falla sin reemplazar
el catálogo por una lista incompleta.

Los iconos públicos están en `assets/projects/` y se asignan mediante
`project_icons` en `data/projects.yml`. Cuando no se ha encontrado un icono
propio, se usa una ilustración creada para el catálogo; los nuevos proyectos
sin icono y los privados muestran un monograma neutro. Añade el icono público
original al directorio y actualiza ese mapa cuando esté disponible.
Las descripciones y presentaciones personalizadas de proyectos públicos se
configuran en `cards`. Para privados se usa la descripción de GitHub; si no
existe, se utiliza la descripción de `private_descriptions` en el catálogo.

## Autorizar un repositorio privado

La publicación de un repositorio privado requiere dos autorizaciones distintas:
acceso al token y autorización para mostrar su nombre y descripción en el sitio.
La lista, el catálogo y su historial Git son públicos. Comprueba que ambos datos
se puedan divulgar antes de continuar.

1. En GitHub, abre **Settings → Developer settings → Personal access tokens →
   Fine-grained tokens** y selecciona `mangrovex-site-catalog-metadata`.
2. En **Access on @mangrovex**, pulsa **Edit** y, bajo **Only select
   repositories**, agrega el repositorio privado. Conserva todos los ya
   seleccionados y guarda. Mantén como único permiso de repositorio
   **Metadata: Read-only**, sin permisos de cuenta, contenido ni escritura.
   El token también puede leer los repositorios públicos. GitHub permite hasta
   50 repositorios en la selección: si se alcanza ese límite, habrá que revisar
   la arquitectura de acceso antes de agregar más.
3. Añade el nombre exacto del repositorio a `private_allowlist` en
   `data/projects.yml` y publica el cambio en `main`. Esta lista se compara sin
   distinguir mayúsculas y minúsculas. Para una descripción alternativa cuando
   GitHub no tenga una, añádela a `private_descriptions` en el mismo archivo.
   Si GitHub ya tiene descripción, esta tiene prioridad.
4. En **Actions → Sincronizar proyectos**, comprueba la ejecución provocada por
   el cambio o usa **Run workflow** en `main`. Verifica que termine correctamente
   y que la tarjeta aparezca en el sitio con solo nombre y descripción. Revisa
   que la ejecución haya comprobado el acceso a todos los nombres autorizados.

Si falta algún nombre de `private_allowlist` en la respuesta de GitHub, la
sincronización falla antes de modificar el catálogo. Esto puede indicar falta de
acceso, un nombre incorrecto, cambio de nombre, eliminación o transferencia;
GitHub no permite distinguir estas situaciones con esta comprobación. Revisa el
alcance del token y la lista. Un repositorio autorizado que ahora sea público se
considera accesible y se muestra como público. La validación no garantiza que la
lista completa de repositorios públicos esté disponible.

Para retirar un privado, elimina su nombre de `private_allowlist` y ejecuta la
sincronización; también retira su acceso del token si ya no se necesita. La
retirada no borra los datos del historial Git, copias ni buscadores. Si un
repositorio se elimina o se reutiliza su nombre, revisa la lista de autorización.

## Renovar el token antes de que venza

El token actual se llama `mangrovex-site-catalog-metadata`. GitHub indica que
vence el **26 de febrero de 2027**; consulta siempre la fecha vigente en la
configuración del token, porque cambia al renovarlo. Planifica la renovación con
antelación. Si vence, la sincronización falla y el catálogo publicado permanece
con los últimos datos generados.

Para evitar una interrupción, crea primero un token de reemplazo y cambia el
secreto antes de revocar el anterior:

1. Abre **Settings → Developer settings → Personal access tokens → Fine-grained
   tokens** en la cuenta `mangrovex` y genera un nuevo token con un nombre
   identificable y una fecha de expiración apropiada.
2. Selecciona el propietario `mangrovex`, **Only select repositories** y todos
   los privados que deban seguir publicados. Confirma que el único permiso de
   repositorio sea **Metadata: Read-only** y que no existan permisos de cuenta,
   de contenido ni de escritura.
3. Copia el valor mostrado una sola vez. En el repositorio
   `mangrovex/mangrovex.github.io`, abre **Settings → Secrets and variables →
   Actions → Repository secrets**, elige **GH_PAT → Update**, pega el valor y
   guarda. No lo pegues en el chat, archivos, comandos con argumentos, capturas
   ni logs. GitHub no permite leer después el valor guardado en el secreto.
4. Ejecuta **Actions → Sincronizar proyectos → Run workflow** en `main`. Comprueba
   el resultado, el catálogo y los proyectos privados esperados; revisa también
   **pages build and deployment** si hubo cambios. Si falla, corrige el secreto
   o los permisos antes de revocar el token anterior.
5. Una vez validado el reemplazo, elimina o revoca el token anterior en la
   configuración de tokens y registra la nueva fecha de vencimiento en esta guía.

Si se usa **Regenerate token** en lugar de crear uno nuevo, el valor anterior
se invalida y cualquier integración que lo use debe actualizarse. Sustituye
`GH_PAT` inmediatamente y realiza la misma comprobación. El paso de diagnóstico
que informa de alcances clásicos no demuestra los permisos de un token granular:
revísalos en la página de configuración del propio token.

Referencias: [tokens de acceso personal de GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) y
[secretos de GitHub Actions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).
