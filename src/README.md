# Desafío: Filtrado de Astronautas con Pandas

Este proyecto procesa un archivo de datos de astronautas para identificar a los candidatos que cumplen con los requisitos físicos y académicos.

## Pasos

1. **Crear el DataFrame** a partir del archivo entregado.
2. **Calcular el IMC** (Índice de Masa Corporal) usando la fórmula correspondiente y agregarlo como columna `IMC`.
3. **Calcular el promedio de evaluaciones**: promedio de las 4 columnas de evaluaciones, agregado como columna `promedio_evaluaciones`.
4. **Filtrar por IMC adecuado**: el candidato debe tener un IMC entre 18.5 y 24.9 (inclusive).
5. **Filtrar por evaluaciones**: sobre el resultado anterior, el `promedio_evaluaciones` debe ser mayor o igual a 87.
6. **Reiniciar el índice** del DataFrame resultante (para que empiece en 0 de forma ordenada).
7. **Marcar como calificados**: modificar la columna `califica` para que diga `"Si"` en todas las filas del DataFrame resultante.
8. **Exportar a CSV**: guardar el resultado en un archivo llamado `astronautas_calificados.csv`, separado por comas.

## Resultado esperado

Un archivo `astronautas_calificados.csv` que contiene únicamente los candidatos que:
- Tienen un IMC saludable (18.5 – 24.9), **y**
- Obtuvieron un promedio de evaluaciones ≥ 87.

Todos marcados con `califica = "Si"`.