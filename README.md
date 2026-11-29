# mangrovex.github.io

Sitio personal de Manuel Vega y catálogo de sus repositorios en GitHub.

## Catálogo

La Action **Sincronizar proyectos** actualiza `data/projects.json` cada 15 minutos,
manual o automáticamente al cambiar la configuración. Consulta GitHub con el
secreto `GH_PAT`, que necesita acceso de lectura a los metadatos de los
repositorios públicos y privados de la cuenta.

Cada repositorio tiene una tarjeta. Los públicos pueden incluir un enlace y
metadatos públicos; los privados solo incluyen nombre y descripción, sin enlace
ni otros metadatos. Las iniciativas Cognira ya publicadas permanecen destacadas.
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
