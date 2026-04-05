---
id: hipotesis-a
title: Hipótesis A — AND de 4 condiciones
sidebar_label: Hipótesis A
sidebar_position: 1
---

# Hipótesis A — AND de 4 condiciones independientes

La señal se dispara **solo cuando los 4 factores se cumplen simultáneamente**.

```
Comprar = RSI < 50  AND  MACD hist > 0  AND  ADX > 20  AND  Vol > SMA(vol)
Vender  = RSI > 50  AND  MACD hist < 0  AND  ADX > 20  AND  Vol > SMA(vol)
```

**Estado**: Implementada y probada. Genera demasiadas señales consecutivas cuando se usa condición de estado continuo, o muy pocas cuando se usa crossover puntual. Descartada en favor de la Hipótesis C.
