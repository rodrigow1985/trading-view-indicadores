---
id: fibonacci
title: Fibonacci Automático
sidebar_label: Fibonacci
sidebar_position: 5
---

# Fibonacci Automático

El módulo de Fibonacci calcula automáticamente los niveles de retroceso de Fibonacci sobre el máximo y mínimo de las últimas N velas.

## Activación

- **Input "Activar Fibonacci"**: `false` por defecto
- **Período de lookback**: 150 velas

## Niveles disponibles

| Nivel | Activado por defecto |
|-------|---------------------|
| 0.000 | No |
| 0.236 | No |
| **0.382** | **Sí** |
| 0.500 | No |
| **0.618** | **Sí** |
| 0.786 | No |
| 1.000 | No |

Cada nivel puede activarse o desactivarse individualmente desde los ajustes.

## Outputs visuales

Cada nivel activo genera **dos outputs**:
1. **Label** — etiqueta con el valor del nivel
2. **Línea** — línea horizontal en el nivel de precio correspondiente

El input **"Máximo y Mínimo"** activa dos outputs adicionales:
- **Fibonacci Alto** (verde) — marca el máximo del período
- **Fibonacci Bajo** (rojo) — marca el mínimo del período

## Parámetros configurables

| Input | Default | Descripción |
|-------|---------|-------------|
| Activar Fibonacci | `false` | Toggle principal del módulo |
| Periodos para el Fibonacci | 150 | Lookback para calcular máximo y mínimo |
| Máximo y Mínimo | `false` | Muestra líneas del rango usado |
| Nivel 0.000 | `false` | Toggle individual por nivel |
| Nivel 0.236 | `false` | Toggle individual por nivel |
| Nivel 0.382 | `true` | Toggle individual por nivel |
| Nivel 0.500 | `false` | Toggle individual por nivel |
| Nivel 0.618 | `true` | Toggle individual por nivel |
| Nivel 0.786 | `false` | Toggle individual por nivel |
| Nivel 1.000 | `false` | Toggle individual por nivel |

:::note
El nivel 1.618 (extensión) **no está incluido** en el indicador.
:::
