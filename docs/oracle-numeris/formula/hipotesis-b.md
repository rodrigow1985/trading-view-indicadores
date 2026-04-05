# Hipótesis B — Score ponderado normalizado con umbral

## Idea central

En lugar de requerir que los 4 factores se cumplan al mismo tiempo (AND estricto), cada factor contribuye con un puntaje parcial. Se suman ponderados y si el total supera un umbral, se genera la señal.

Esto permite que una condición muy fuerte compense otra débil. Por ejemplo: RSI muy oversold + MACD fuerte puede disparar señal aunque el ADX no sea muy alto.

---

## Cómo funciona cada factor

### Factor 1: Momentum → RSI normalizado

El RSI va de 0 a 100. Se normaliza a un rango de -1 a +1 para que sea comparable con los otros factores.

```
rsi_raw     = ta.rsi(close, 14)
rsi_score   = (50 - rsi_raw) / 50
```

- RSI = 0 (oversold extremo)  → score = +1.0  (señal de compra máxima)
- RSI = 50 (neutro)            → score =  0.0  (sin contribución)
- RSI = 100 (overbought ext.)  → score = -1.0  (señal de venta máxima)

> El score es positivo cuando el RSI está por debajo de 50 (favorece compra) y negativo cuando está por encima (favorece venta).

---

### Factor 2: Direccionalidad → MACD normalizado

El histograma del MACD tiene magnitud variable según el activo y la escala de precio. Se normaliza dividiéndolo por un ATR para hacerlo comparable.

```
[macd_line, signal_line, histogram] = ta.macd(close, 12, 26, 9)
atr_val     = ta.atr(14)
macd_score  = histogram / atr_val
macd_score  := math.max(-1, math.min(1, macd_score))  // clamp entre -1 y +1
```

- Histograma positivo y grande → score positivo → favorece compra
- Histograma negativo y grande → score negativo → favorece venta
- Histograma cercano a cero → score ~0 → no contribuye

---

### Factor 3: Fuerza → ADX normalizado

El ADX va de 0 a 100 pero raramente supera 60. Se convierte en un multiplicador: a mayor ADX, más peso tienen los otros factores. No tiene dirección propia (solo amplifica).

```
adx_raw     = ta.dmi(14, 14)  // tercer valor del array
adx_score   = math.min(adx_raw / 40, 1.0)  // 0 a 1, máximo en ADX=40
```

- ADX = 0  → multiplicador = 0.0 (mercado lateral, apaga la señal)
- ADX = 20 → multiplicador = 0.5 (tendencia moderada)
- ADX = 40 → multiplicador = 1.0 (tendencia fuerte, peso máximo)

> En esta hipótesis el ADX actúa como amplificador, no como filtro binario. Con ADX muy bajo la señal se atenúa pero no se elimina por completo (a diferencia de la Hipótesis A).

---

### Factor 4: Volumen → Ratio sobre promedio normalizado

Se mide cuántas veces el volumen actual supera su promedio. Se normaliza para que tenga rango -1 a +1.

```
vol_avg     = ta.sma(volume, 20)
vol_ratio   = volume / vol_avg          // 1.0 = promedio normal, 2.0 = doble
vol_score   = math.min((vol_ratio - 1) / 2, 1.0)  // 0 a 1
```

- Volumen = promedio   → score = 0.0 (neutro)
- Volumen = 2× promedio → score = 0.5
- Volumen = 3× promedio → score = 1.0 (spike fuerte)

> El volumen solo amplifica la señal cuando hay spike. Volumen bajo no genera score negativo (no penaliza la señal de compra).

---

## Fórmula de combinación

```
// Pesos por factor (deben sumar 1.0)
peso_momentum     = 0.35
peso_direccion    = 0.35
peso_fuerza       = 0.20
peso_volumen      = 0.10

// Score total (-1 a +1)
score_base = (rsi_score * peso_momentum) + (macd_score * peso_direccion)
score_total = score_base * (0.5 + adx_score * 0.5) + (vol_score * peso_volumen)

// Umbrales
umbral_compra =  0.3   // score > 0.3 → comprar
umbral_venta  = -0.3   // score < -0.3 → vender

// Señales
comprar = score_total >  umbral_compra
vender  = score_total < -umbral_venta
```

---

## Comportamiento esperado

```
Ejemplo — señal de compra fuerte:
  RSI = 25      → rsi_score  = +1.0 (muy oversold)
  MACD hist > 0 → macd_score = +0.6 (positivo moderado)
  ADX = 30      → adx_score  = +0.75 (tendencia buena)
  Vol = 2× avg  → vol_score  = +0.5 (spike moderado)

  score = (1.0×0.35 + 0.6×0.35) × (0.5 + 0.75×0.5) + (0.5×0.10)
        = 0.56 × 0.875 + 0.05
        = 0.49 + 0.05 = 0.54  → supera umbral 0.3 → COMPRAR ✓

Ejemplo — señal bloqueada por mercado lateral:
  RSI = 35      → rsi_score  = +0.3 (levemente oversold)
  MACD hist > 0 → macd_score = +0.2
  ADX = 8       → adx_score  = +0.2 (muy lateral)
  Vol = normal  → vol_score  = +0.0

  score = (0.3×0.35 + 0.2×0.35) × (0.5 + 0.2×0.5) + 0
        = 0.175 × 0.6
        = 0.105  → no supera umbral 0.3 → sin señal ✓
```

---

## Fortalezas y debilidades

**Fortalezas:**
- Más flexible que Hipótesis A: una condición muy fuerte puede generar señal sola
- El ADX como amplificador explica naturalmente las zonas sin señales
- Los pesos son ajustables — permite calibrar cuál factor importa más
- El umbral es ajustable como input

**Debilidades:**
- Más compleja de implementar y de depurar
- Los pesos y umbrales son arbitrarios — necesitan calibración contra los ejemplos
- La normalización del MACD por ATR puede dar resultados inesperados en activos con baja volatilidad

---

## Variantes a probar

| Variante | Cambio | Efecto esperado |
|----------|--------|-----------------|
| B1 | Pesos 0.40/0.30/0.20/0.10 (más peso a RSI) | Más orientado a oversold/overbought |
| B2 | ADX como filtro binario (multiplica por 0 si ADX < 20) | Híbrido A+B |
| B3 | Umbral variable según volatilidad (ATR) | Señales adaptativas al mercado |
| B4 | Agregar Stochastic como 5to factor de momentum | Confirmación doble de oversold |

---

## Estado

- [ ] Implementado en Pine Script
- [ ] Comparado visualmente con ejemplos
- [ ] Pesos calibrados
- [ ] Validado o descartado
