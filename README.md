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

## Credencial de sincronización

`GH_PAT` debe ser un token de acceso preciso (fine-grained), del propietario
correspondiente, limitado a los repositorios necesarios y con permiso de
repositorio **Metadata: Read-only**, sin permisos de escritura ni acceso a
contenido. Para descubrir automáticamente nuevos repositorios privados antes de
autorizarlos, el token debe abarcar todos los repositorios de la cuenta; si se
seleccionan repositorios concretos, hay que conceder acceso también a cada nuevo
repositorio. Revisa su propietario, alcance, caducidad y rotación en la
configuración del token de GitHub. El valor y sus permisos no se pueden
inspeccionar desde el secreto de Actions.

La lista y el catálogo son públicos. Retirar una entrada impide futuras
publicaciones, pero el historial Git, copias y buscadores pueden conservar
información ya publicada. Revisa la lista cuando un repositorio se elimine o
se reutilice su nombre.
