---
id: hipotesis-b
title: Hipótesis B — Score ponderado
sidebar_label: Hipótesis B
sidebar_position: 2
---

# Hipótesis B — Score ponderado normalizado con umbral

Cada factor contribuye con un puntaje parcial. Se suman ponderados y si el total supera un umbral, se genera la señal.

```
score = (rsi_score × 0.35) + (macd_score × 0.35) + (adx_score × 0.20) + (vol_score × 0.10)

Comprar = score >  0.3
Vender  = score < -0.3
```

**Estado**: Documentada, no implementada. Tiene el mismo problema que A: el score puede permanecer sobre el umbral durante muchas velas consecutivas, generando demasiadas señales.
