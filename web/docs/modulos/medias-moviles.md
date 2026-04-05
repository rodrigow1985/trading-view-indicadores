---
id: medias-moviles
title: Medias Móviles
sidebar_label: Medias Móviles
sidebar_position: 2
---

# Medias Móviles

El indicador incluye hasta 3 medias móviles configurables (MA1, MA2, MA3) que se superponen sobre el gráfico de precio.

## Configuración por defecto

| Media | Estado | Tipo | Período |
|-------|--------|------|---------|
| MA1 | **Activada** | EMA | 20 |
| MA2 | Desactivada | EMA | 50 |
| MA3 | Desactivada | EMA | 200 |

## Coloración dinámica

Las medias móviles cambian de color según la dirección del precio:

- **MA1**: 5 slots de color (coloración más granular)
- **MA2 y MA3**: 3 slots de color cada una

Los colores indican visualmente si el precio está por encima o por debajo de la media, y si la pendiente es alcista o bajista.

## Input "Color de EMAS Standard"

Cuando está activado (`true`), aplica un esquema de color estándar fijo en lugar de la coloración dinámica.

- **Default**: `false` (coloración dinámica activada)

## Parámetros configurables

Cada media móvil tiene sus propios inputs:

| Input | Descripción |
|-------|-------------|
| Activar MAx | Toggle para mostrar/ocultar la media |
| Tipo | EMA / SMA / WMA |
| Período | Cantidad de velas del período |

## Uso recomendado

- **EMA 20**: Referencia de corto plazo. Útil en H4 e H1 para identificar la dirección inmediata.
- **EMA 50**: Referencia de mediano plazo. Cruce con EMA 20 puede indicar cambio de tendencia.
- **EMA 200**: Referencia macro. Por encima = mercado alcista de largo plazo.
