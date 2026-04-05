# Hipótesis A — AND de 4 condiciones independientes

## Idea central

Cada uno de los 4 factores (momentum, direccionalidad, fuerza, volumen) se evalúa de forma independiente con su propio indicador. La señal de compra o venta se dispara **solo cuando los 4 se cumplen al mismo tiempo**.

Es la hipótesis más simple y la primera a probar.

---

## Cómo funciona cada factor

### Factor 1: Momentum → RSI

El RSI (Relative Strength Index) mide si el precio se está moviendo con fuerza hacia arriba o hacia abajo en las últimas N velas.

- **RSI < 50** → el precio tiene momentum bajista o está recuperando desde abajo → condición de compra
- **RSI > 50** → el precio tiene momentum alcista o está cayendo desde arriba → condición de venta

```
Compra: rsi < 50   (el precio viene de abajo y puede subir)
Venta:  rsi > 50   (el precio viene de arriba y puede bajar)
```

> También se puede usar el cruce (crossover/crossunder) del RSI sobre 50 en lugar del valor absoluto, para capturar solo el momento exacto del cambio.

**Período sugerido:** RSI 14 (estándar)

---

### Factor 2: Direccionalidad → MACD histograma

El MACD mide la diferencia entre dos EMAs. Su histograma (la diferencia entre la línea MACD y su señal) muestra si el momentum está acelerando hacia arriba o hacia abajo.

- **Histograma > 0** → el precio acelera hacia arriba → condición de compra
- **Histograma < 0** → el precio acelera hacia abajo → condición de venta

```
Compra: macd_histogram > 0   (aceleración positiva)
Venta:  macd_histogram < 0   (aceleración negativa)
```

> Alternativamente: usar el cruce de la línea MACD sobre su señal (más estricto, menos señales).

**Parámetros sugeridos:** MACD(12, 26, 9) estándar

---

### Factor 3: Fuerza → ADX

El ADX (Average Directional Index) mide la fuerza de la tendencia sin importar su dirección. Un ADX alto significa que hay una tendencia fuerte (alcista o bajista). Un ADX bajo significa lateralización.

- **ADX > 20** → hay tendencia suficiente para operar → el filtro se cumple
- **ADX < 20** → mercado lateral → no generar señal

```
Filtro activo: adx > 20   (el mercado tiene tendencia)
```

> Esto explica las zonas sin señales observadas en los ejemplos: cuando el precio está lateral el ADX baja y el filtro bloquea la señal.

**Período sugerido:** ADX 14 estándar

---

### Factor 4: Volumen → Volumen sobre promedio

Compara el volumen de la vela actual contra el promedio de las últimas N velas. Una señal respaldada por volumen alto tiene más probabilidad de ser genuina.

- **Volumen actual > promedio(volumen, 20)** → hay interés real del mercado → condición activa
- **Volumen actual < promedio** → movimiento sin convicción → no generar señal

```
Compra/Venta: volume > sma(volume, 20)   (volumen por encima del promedio)
```

**Período sugerido:** SMA 20 del volumen

---

## Fórmula completa

```
// Inputs
rsi_period    = 14
macd_fast     = 12
macd_slow     = 26
macd_signal   = 9
adx_period    = 14
adx_threshold = 20
vol_period    = 20

// Cálculos
rsi_val              = ta.rsi(close, rsi_period)
[macd_line, signal_line, histogram] = ta.macd(close, macd_fast, macd_slow, macd_signal)
[diplus, diminus, adx_val]          = ta.dmi(adx_period, adx_period)
vol_avg              = ta.sma(volume, vol_period)

// Condiciones individuales
momentum_bull  = rsi_val < 50
momentum_bear  = rsi_val > 50
dir_bull       = histogram > 0
dir_bear       = histogram < 0
fuerza_ok      = adx_val > adx_threshold
volumen_ok     = volume > vol_avg

// Señales finales
comprar = momentum_bull AND dir_bull AND fuerza_ok AND volumen_ok
vender  = momentum_bear AND dir_bear AND fuerza_ok AND volumen_ok
```

---

## Comportamiento esperado

**Fortalezas:**
- Simple de implementar y de entender
- Cada condición tiene un propósito claro
- El filtro ADX explica las zonas sin señales observadas en los ejemplos
- Puede generar señales consecutivas del mismo tipo (mientras se cumplen las 4 condiciones)

**Debilidades:**
- Al requerir 4 condiciones simultáneas puede ser demasiado restrictivo → pocas señales
- Todas las condiciones pesan igual (no hay ponderación)
- Los umbrales (rsi=50, adx=20, vol promedio) son fijos — podrían necesitar ajuste
- No reproduce bien el comportamiento de aparecer/desaparecer durante la vela (eso requeriría condiciones que cambien intra-vela)

**Señales consecutivas:**
Si las 4 condiciones se mantienen activas en velas sucesivas, el indicador mostrará "Comprar" en cada vela. Esto coincide con lo observado en los ejemplos donde aparecen 3-4 "Vender" o "Comprar" seguidos.

---

## Variantes a probar

| Variante | Cambio | Efecto esperado |
|----------|--------|-----------------|
| A1 | RSI cruce de 50 en lugar de valor < 50 | Menos señales, más precisas |
| A2 | MACD cruce en lugar de histograma > 0 | Señales solo al inicio del movimiento |
| A3 | ADX > 25 en lugar de 20 | Menos señales, solo tendencias fuertes |
| A4 | Volumen > 1.5× promedio | Señales solo con spike de volumen significativo |

---

## Estado

- [ ] Implementado en Pine Script
- [ ] Comparado visualmente con ejemplos
- [ ] Parámetros ajustados
- [ ] Validado o descartado
