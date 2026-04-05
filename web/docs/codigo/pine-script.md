---
id: pine-script
title: Código Pine Script v6
sidebar_label: Pine Script v6
sidebar_position: 1
---

# Código Pine Script v6

Versión actual del indicador en desarrollo. Copiá el código y pegalo en el **Pine Editor** de TradingView.

:::warning En desarrollo
Este código corresponde a la Hipótesis C de la fórmula de señales. Las señales de compra/venta están siendo calibradas para replicar el comportamiento del Oracle Numeris original.
:::

## Cómo usar

1. Copiá el código con el botón de arriba a la derecha del bloque
2. Abrí TradingView → Pine Editor (`</>`)
3. Borrá el contenido existente y pegá
4. **Save** → **Add to chart**

## Código

```pine
//@version=6
indicator("Oracle Numeris — Hipótesis C (Test)", overlay=true, max_labels_count=500)

// =============================================================================
// HIPÓTESIS C — Oscilador custom que cruza cero
//
// Los 4 factores se combinan en un único oscilador continuo.
// La señal dispara cuando el oscilador CRUZA CERO — una señal por reversión,
// no en cada barra.
//
// Componentes:
//   1. Momentum      → RSI centrado en cero          (peso 0.35)
//   2. Direccionalidad → MACD histograma / ATR        (peso 0.30)
//   3. Fuerza         → DMI direccional × amplif ADX (peso 0.25)
//   4. Volumen        → Amplificador puro 0-1         (peso 0.10)
// =============================================================================


// ─── INPUTS ───────────────────────────────────────────────────────────────────

// Momentum — RSI
i_rsi_period   = input.int(14,   "Período",             group="1 · Momentum (RSI)",        minval=1)

// Direccionalidad — MACD normalizado por ATR
i_macd_fast    = input.int(12,   "Rápida",              group="2 · Direccionalidad (MACD)", minval=1)
i_macd_slow    = input.int(26,   "Lenta",               group="2 · Direccionalidad (MACD)", minval=1)
i_macd_signal  = input.int(9,    "Señal",               group="2 · Direccionalidad (MACD)", minval=1)
i_atr_period   = input.int(14,   "Período ATR",         group="2 · Direccionalidad (MACD)", minval=1, tooltip="Normaliza el histograma MACD por ATR para hacerlo comparable entre activos y timeframes")

// Fuerza — DMI direccional amplificado por ADX
i_dmi_period   = input.int(14,   "Período DMI/ADX",     group="3 · Fuerza (DMI/ADX)",      minval=1)
i_adx_max      = input.int(40,   "ADX máximo",          group="3 · Fuerza (DMI/ADX)",      minval=10, maxval=100, tooltip="ADX a partir del cual el amplificador llega a 1.0 (tendencia máxima). Valores típicos: 30-50")

// Volumen
i_vol_period   = input.int(20,   "Período SMA",         group="4 · Volumen",               minval=1)

// Pesos — deben sumar 1.0 idealmente
i_w_momentum   = input.float(0.35, "Peso Momentum",         group="5 · Pesos", minval=0.0, maxval=1.0, step=0.05)
i_w_direccion  = input.float(0.30, "Peso Direccionalidad",  group="5 · Pesos", minval=0.0, maxval=1.0, step=0.05)
i_w_fuerza     = input.float(0.25, "Peso Fuerza",           group="5 · Pesos", minval=0.0, maxval=1.0, step=0.05)
i_w_volumen    = input.float(0.10, "Peso Volumen",          group="5 · Pesos", minval=0.0, maxval=1.0, step=0.05)

// Señales
i_suavizado     = input.int(3,     "Suavizado EMA del oscilador", group="6 · Señales", minval=1, maxval=20, tooltip="Suaviza el oscilador antes de detectar cruces. Mayor valor = menos ruido, menos señales. 1 = sin suavizado")
i_umbral        = input.float(0.1, "Umbral de cruce",             group="6 · Señales", minval=0.0, maxval=0.5, step=0.01, tooltip="El oscilador debe superar este valor para disparar señal. 0 = cruce exacto de cero. 0.1 = filtro de cruces débiles")
i_modo_continuo = input.bool(false, "Señales continuas (osc > umbral / < -umbral)", group="6 · Señales", tooltip="false = señal solo al cruce (una por reversión). true = señal en cada vela mientras el oscilador supere el umbral")

// Diagnóstico
i_debug        = input.bool(false, "Colorear fondo según oscilador",   group="Diagnóstico")
i_mostrar_val  = input.bool(false, "Mostrar valor numérico del oscilador", group="Diagnóstico", tooltip="Muestra el valor del oscilador sobre cada vela. Útil para calibrar umbrales")


// ─── CÁLCULOS ─────────────────────────────────────────────────────────────────

// Componente 1 — Momentum (RSI centrado en cero)
rsi_raw        = ta.rsi(close, i_rsi_period)
comp_momentum  = (50.0 - rsi_raw) / 50.0

// Componente 2 — Direccionalidad (MACD histograma normalizado por ATR)
[_macd_line, _signal_line, macd_hist] = ta.macd(close, i_macd_fast, i_macd_slow, i_macd_signal)
atr_val        = ta.atr(i_atr_period)
comp_dir       = math.max(-1.0, math.min(1.0, macd_hist / atr_val))

// Componente 3 — Fuerza (DMI direccional × amplificador ADX)
[diplus, diminus, adx_val] = ta.dmi(i_dmi_period, i_dmi_period)
di_diff        = (diplus - diminus) / 100.0
adx_amplif     = math.min(adx_val / i_adx_max, 1.0)
comp_fuerza    = di_diff * adx_amplif

// Componente 4 — Volumen (solo amplifica, sin dirección)
vol_avg        = ta.sma(volume, i_vol_period)
vol_ratio      = volume / vol_avg
comp_volumen   = math.max(0.0, math.min((vol_ratio - 1.0) / 2.0, 1.0))


// ─── OSCILADOR FINAL ──────────────────────────────────────────────────────────

osc_base   = (comp_momentum * i_w_momentum) +
             (comp_dir      * i_w_direccion) +
             (comp_fuerza   * i_w_fuerza)

vol_amplif  = 1.0 + (comp_volumen * i_w_volumen)
oracle_osc  = osc_base * vol_amplif

// Suavizado EMA para reducir ruido antes de detectar cruces
oracle_osc_smooth = ta.ema(oracle_osc, i_suavizado)


// ─── SEÑALES ──────────────────────────────────────────────────────────────────

senal_compra = i_modo_continuo ? oracle_osc_smooth >  i_umbral : ta.crossover(oracle_osc_smooth,  i_umbral)
senal_venta  = i_modo_continuo ? oracle_osc_smooth < -i_umbral : ta.crossunder(oracle_osc_smooth, -i_umbral)


// ─── VISUALIZACIÓN ────────────────────────────────────────────────────────────

if senal_compra
    label.new(
         x         = time,
         y         = close,
         xloc      = xloc.bar_time,
         text      = "Comprar",
         style     = label.style_label_up,
         color     = color.rgb(27, 120, 27),
         textcolor = color.white,
         size      = size.small)

if senal_venta
    label.new(
         x         = time,
         y         = close,
         xloc      = xloc.bar_time,
         text      = "Vender",
         style     = label.style_label_down,
         color     = color.new(color.fuchsia, 0),
         textcolor = color.white,
         size      = size.small)


// ─── DIAGNÓSTICO ──────────────────────────────────────────────────────────────

bg_color = i_debug ?
     senal_compra                      ? color.new(color.rgb(27, 120, 27), 60) :
     senal_venta                       ? color.new(color.fuchsia,          60) :
     oracle_osc_smooth >  i_umbral     ? color.new(color.rgb(27, 120, 27), 88) :
     oracle_osc_smooth < -i_umbral     ? color.new(color.fuchsia,          88) :
     na : na

bgcolor(bg_color)

if i_mostrar_val
    label.new(
         x         = time,
         y         = high,
         xloc      = xloc.bar_time,
         text      = str.tostring(math.round(oracle_osc_smooth * 1000) / 1000),
         style     = label.style_none,
         textcolor = oracle_osc_smooth > 0 ? color.rgb(27, 120, 27) : color.fuchsia,
         size      = size.tiny)
```
