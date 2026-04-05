---
id: senales
title: Señales Compass
sidebar_label: Señales Compass
sidebar_position: 1
---

# Señales Compass (Compra / Venta)

Las señales son el núcleo del indicador. Aparecen directamente sobre el gráfico de precio como etiquetas de texto.

## Visualización

| Señal | Texto | Color | Posición |
|-------|-------|-------|----------|
| Compra | **Comprar** | Verde oscuro | Debajo de la vela |
| Venta | **Vender** | Magenta | Encima de la vela |

## Cómo se generan

La señal requiere que **cuatro factores** se cumplan simultáneamente:

```
Comprar = Momentum alcista
        AND Direccionalidad alcista
        AND Tendencia fuerte (ADX)
        AND Volumen sobre promedio

Vender  = Momentum bajista
        AND Direccionalidad bajista
        AND Tendencia fuerte (ADX)
        AND Volumen sobre promedio
```

## Comportamiento durante la vela

Las señales recalculan en tiempo real mientras la vela se está formando. Pueden **aparecer y desaparecer** durante el progreso de la vela — esto es normal y esperado.

Una señal es **definitiva** solo cuando la vela cierra.

:::warning Importante
No operes basándote en una señal que apareció durante la vela. Esperá al cierre para confirmar.
:::

## Take Profit

Cuando se activan, el indicador puede mostrar hasta 3 niveles de Take Profit:

| Nivel | Default | Descripción |
|-------|---------|-------------|
| TP1 | 2.5% | Objetivo conservador |
| TP2 | 5.0% | Objetivo intermedio |
| TP3 | 10.0% | Objetivo agresivo |

Los TP están desactivados por defecto y son configurables como porcentaje desde los ajustes.

## Parámetros configurables

| Input | Default | Descripción |
|-------|---------|-------------|
| Período RSI | 14 | Período del indicador de momentum |
| MACD Rápida | 12 | EMA rápida del MACD |
| MACD Lenta | 26 | EMA lenta del MACD |
| MACD Señal | 9 | Línea de señal del MACD |
| Período ADX | 14 | Período del ADX |
| Umbral ADX | 20 | ADX mínimo para considerar tendencia activa |
| Período Volumen | 20 | Período de la SMA de volumen |
