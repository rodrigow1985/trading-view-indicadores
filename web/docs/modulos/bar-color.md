---
id: bar-color
title: Velas en Tendencia (Bar Color)
sidebar_label: Bar Color
sidebar_position: 7
---

# Velas en Tendencia (Bar Color)

El módulo Bar Color colorea las velas del gráfico según el estado de la tendencia, añadiendo una capa visual de información sobre el precio.

## Activación

Un único input toggle activa o desactiva la coloración de velas. Por defecto está desactivado.

## Esquema de colores

El indicador usa **7 slots de color** (Color 0 al Color 6), cada uno asociado a una condición de mercado distinta.

| Slot | Condición |
|------|-----------|
| Color 0 | — |
| Color 1 | — |
| Color 2 | — |
| Color 3 | — |
| Color 4 | — |
| Color 5 | — |
| Color 6 | — |

:::note Datos no confirmados
Las condiciones exactas que activan cada color no han sido confirmadas aún. Esta sección se actualizará una vez validadas.
:::

## Implementación técnica

Se implementa con `barcolor()` de Pine Script, que colorea las velas del gráfico principal sin necesidad de un panel separado.
