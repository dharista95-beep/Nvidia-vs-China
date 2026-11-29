# Declaración de uso de inteligencia artificial

**Herramienta:** Claude (Anthropic), usado como asistente durante el proyecto, del 20 al 29 de noviembre de 2026. El equipo revisó y decidió la versión final.

*La reflexión del equipo y la decisión final sobre recomendaciones corresponden al equipo.*

## Para qué se usó

| Tarea | Qué hizo la IA | Qué revisó o decidió el equipo |
|---|---|---|
| Búsqueda de fuentes | Localizó los reportes de Nvidia y ASML en SEC EDGAR, los comunicados de la SIA y notas de prensa sobre eventos de 2025-2026. | Confirmar que cada fuente es pertinente y que las fechas coinciden con lo citado. |
| Código (Process y Analyze) | Redactó los notebooks de descarga, limpieza, validación, estudio de eventos y gráficas en Python. | Indicar el prompt para que se redactaran los notebooks, correr el notebook, revisar las validaciones y entender cada paso. |
| Borradores de las 6 fases | Mejoró el planteamiento del problema, los 5 porqués, las brechas, la interpretación de resultados y las recomendaciones con KPIs, con base en los datos. | Darle las preguntas que se querían contestar, ajustar la redacción, validar la lógica y decidir la versión final. |
| App Streamlit (21-nov-2026) | Programó la app que recorre las 6 fases, la página de limpieza por base, el tablero y la pestaña "Modelo para decidir" (entrenamiento, validación, proyección y regla de decisión). | Darle los prompts con los puntos que se querían ver en la app, revisar que el modelo y sus umbrales tengan sentido para el caso, entender cómo se eligió el modelo y qué significa su error, y validar cada pestaña de la app. |
| Bitácora | Documentó las decisiones de limpieza tomadas en el código. | Confirmar que reflejan los criterios del equipo. |
| Documento final y app | Redactó el documento en lenguaje sencillo y la aplicación; propuso los umbrales de la regla de decisión. | Validar umbrales, redacción final, reflexión y agradecimientos. |
| Revisión y actualización (21 y 22-nov-2026) | Verificó los tres pendientes de fuentes; agregó los hechos de noviembre de 2026, las estimaciones de IDC sobre Huawei y una prueba del modelo con el trimestre nuevo; corrigió la portada y la bitácora, y simplificó el lenguaje del documento. | Confirmar las cifras nuevas con el comunicado de Nvidia y decidir si se vuelven a correr los cuadernos. |
| Corrección de rumbo (26 al 29-nov-2026) | Midió la reacción de la acción 20 días después de cada noticia; adaptó al estilo del documento el análisis por país del equipo, regeneró su gráfica y redactó la sección 7.4; integró la página por país (6b) a la app y marcó como descartada la regla para el inversionista. | Decidir descartar la regla para el inversionista y reenfocar el proyecto; aportar el análisis por país (Anexo I) y validar los textos. |

## Controles aplicados

- Todas las cifras salen de los archivos de datos, no de lo que la IA "recordaba"; las más importantes se compararon con los reportes oficiales (validación V6 del notebook).
- Los hechos posteriores a mediados de 2025 se verificaron con fuentes externas y con los reportes de Nvidia.
- Se señalan como pendientes los datos que no se pudieron verificar.
- No se ingresaron datos personales ni confidenciales en la herramienta.
- Las relaciones se presentan como coincidencias en el tiempo (asociación), no como causas.
