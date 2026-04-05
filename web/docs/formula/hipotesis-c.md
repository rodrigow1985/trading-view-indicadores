---
id: hipotesis-c
title: Hipótesis C — Oscilador custom
sidebar_label: Hipótesis C
sidebar_position: 3
---

# Hipótesis C — Oscilador custom que cruza cero

Los 4 factores se combinan en un único oscilador continuo. La señal dispara cuando ese oscilador **cruza cero** — una señal por reversión, no por barra.

```
comp_momentum  = (50 - RSI) / 50              // -1 a +1
comp_dir       = clamp(MACD_hist / ATR, -1, 1) // -1 a +1
comp_fuerza    = (DI+ - DI-) / 100 × (ADX/40) // -1 a +1
comp_volumen   = clamp((vol/sma_vol - 1) / 2, 0, 1) // 0 a 1 (amplificador)

osc_base   = comp_momentum×0.35 + comp_dir×0.30 + comp_fuerza×0.25
oracle_osc = osc_base × (1 + comp_volumen×0.10)

Comprar = ta.crossover(EMA(oracle_osc, 3),  0.1)
Vender  = ta.crossunder(EMA(oracle_osc, 3), -0.1)
```

**Estado**: Implementada. En calibración — las señales no coinciden perfectamente con el Oracle Numeris original. Pendiente de ajuste de pesos.

## Por qué esta hipótesis

Esta hipótesis explica mejor el comportamiento observado en el indicador original:
- Las señales aparecen y desaparecen durante la vela (el oscilador puede cruzar y volver)
- Una sola señal por reversión (no señales consecutivas)
- Sensible a la fuerza de la tendencia, no solo a su dirección
