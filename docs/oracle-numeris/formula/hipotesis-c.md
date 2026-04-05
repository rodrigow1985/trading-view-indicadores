# Hipótesis C — Oscilador custom que cruza cero

## Idea central

Los 4 factores se combinan en un único oscilador continuo que sube y baja. La señal de compra se dispara cuando ese oscilador **cruza de negativo a positivo** (crossover de cero), y la de venta cuando **cruza de positivo a negativo** (crossunder de cero).

Este modelo es el que mejor explica el comportamiento de "la señal aparece y desaparece durante la vela": mientras la vela se está formando, el oscilador puede cruzar y volver a cruzar el cero varias veces. Solo cuando la vela cierra el cruce es definitivo.

---

## Por qué un oscilador que cruza cero

En los ejemplos visuales se observa:
- Las señales aparecen y desaparecen durante la formación de la vela
- Las señales son definitivas solo al cierre
- El patrón es similar a un cruce de indicador sobre una línea de referencia

Un oscilador que cruza cero replica exactamente este comportamiento: si a mitad de la vela el oscilador está en +0.05 (cruzó pero apenas), cualquier movimiento pequeño lo puede volver a negativo, borrando la señal. Al cierre, si terminó positivo, la señal queda confirmada.

---

## Construcción del oscilador

### Paso 1 — Componente de momentum (RSI centrado)

El RSI estándar va de 0 a 100. Se centra en cero restándole 50 y dividiendo por 50:

```
rsi_raw      = ta.rsi(close, 14)
comp_momentum = (rsi_raw - 50) / 50
```

- RSI 100 → comp_momentum = +1.0
- RSI 50  → comp_momentum =  0.0
- RSI 0   → comp_momentum = -1.0

> Negativo = oversold = zona de potencial compra
> Positivo = overbought = zona de potencial venta
>
> ⚠️ Ojo con la inversión: RSI bajo = señal de compra, pero en el oscilador queremos que venta sea positivo y compra sea negativo para que el cruce tenga sentido. Se puede invertir con signo negativo.

```
comp_momentum = (50 - rsi_raw) / 50   // invertido: positivo = compra
```

---

### Paso 2 — Componente de direccionalidad (MACD suavizado)

El histograma del MACD ya es un oscilador que cruza cero. Se normaliza por ATR para hacerlo comparable entre activos:

```
[_, _, histogram]  = ta.macd(close, 12, 26, 9)
atr_val            = ta.atr(14)
comp_direccion     = histogram / atr_val
comp_direccion    := math.max(-1, math.min(1, comp_direccion))
```

---

### Paso 3 — Componente de fuerza (ADX direccional)

El ADX por sí solo no tiene dirección. Para darle dirección, se usa la diferencia entre +DI y -DI (las líneas direccionales del ADX):

```
[diplus, diminus, adx_val] = ta.dmi(14, 14)
di_diff        = (diplus - diminus) / 100    // -1 a +1
adx_amplif     = math.min(adx_val / 40, 1)  // 0 a 1
comp_fuerza    = di_diff * adx_amplif        // fuerza y dirección combinadas
```

- +DI > -DI (tendencia alcista fuerte) → comp_fuerza positivo
- -DI > +DI (tendencia bajista fuerte) → comp_fuerza negativo
- ADX bajo → amplificador bajo → contribución atenuada

---

### Paso 4 — Componente de volumen (ratio)

```
vol_avg        = ta.sma(volume, 20)
vol_ratio      = volume / vol_avg
comp_volumen   = math.min((vol_ratio - 1) / 2, 1.0)  // 0 a 1 (solo positivo)
```

El volumen solo amplifica, no da dirección. Se multiplica al final por el signo del oscilador parcial.

---

## Oscilador final

```
// Pesos
w_momentum  = 0.35
w_direccion = 0.30
w_fuerza    = 0.25
w_volumen   = 0.10

// Oscilador base (sin volumen)
osc_base = (comp_momentum * w_momentum) +
           (comp_direccion * w_direccion) +
           (comp_fuerza * w_fuerza)

// Amplificación por volumen
// El volumen solo amplifica en la dirección del oscilador base
vol_mult = 1 + (comp_volumen * w_volumen)
compass_osc = osc_base * vol_mult

// Señales por cruce de cero
comprar = ta.crossover(compass_osc, 0)    // oscilador cruza de negativo a positivo
vender  = ta.crossunder(compass_osc, 0)  // oscilador cruza de positivo a negativo
```

---

## Diagrama del flujo

```
   RSI 14  ─────── normalizar ──────────────┐ × 0.35
                                             │
   MACD(12,26,9) ── normalizar/ATR ─────────┤ × 0.30
                                             │
   DMI(14) (+DI−-DI) × ADX_amplif ──────────┤ × 0.25
                                             │
                              compass_osc ◄──┘
                                  │
                          × (1 + vol_mult)
                                  │
                       Vol/SMA(vol,20) × 0.10
                                  │
                          ┌───────┴────────┐
                     cruce > 0          cruce < 0
                          │                │
                       COMPRAR           VENDER
```

---

## Comportamiento esperado

**Durante la formación de la vela:**
```
Vela alcista en desarrollo:
  t=0 (apertura):  osc = -0.08  → sin señal
  t=1 (mitad):     osc = +0.03  → "Comprar" aparece
  t=2 (retroceso): osc = -0.01  → "Comprar" desaparece
  t=3 (cierre):    osc = +0.12  → "Comprar" aparece y queda confirmado
```

Esto replica exactamente el comportamiento visual observado: la señal aparece y desaparece mientras la vela se forma.

**Señales consecutivas:**
Si el oscilador permanece positivo durante varias velas, el cruce solo se registra una vez (en el primer crossover). Esto generaría menos señales consecutivas que la Hipótesis A. Para replicar señales consecutivas como en los ejemplos, se puede usar `compass_osc > 0` en lugar del cruce:

```
// Variante con señales continuas (mientras el oscilador sea positivo):
comprar = compass_osc > 0
vender  = compass_osc < 0
```

---

## Fortalezas y debilidades

**Fortalezas:**
- Explica mejor el comportamiento de aparecer/desaparecer durante la vela
- Un único número (el oscilador) resume el estado del mercado
- Visualmente comparable contra los paneles de oscilador del ejemplo 3 y 4
- Permite implementar un panel separado (Compass Oscillator = este oscilador)

**Debilidades:**
- La más compleja de implementar
- Difícil calibrar los pesos sin datos históricos
- La normalización del MACD por ATR puede ser inestable
- Sensible al ruido en timeframes bajos

**Hipótesis secundaria interesante:**
El Compass Oscillator (indicador #2 del paquete) podría SER este mismo oscilador mostrado en un panel separado. Los "Bull" que aparecen en el panel medio de los ejemplos 3 y 4 podrían ser los cruces de este oscilador desde abajo de cero.

---

## Variantes a probar

| Variante | Cambio | Efecto esperado |
|----------|--------|-----------------|
| C1 | Usar `osc > 0` en lugar de crossover | Señales consecutivas, más como los ejemplos |
| C2 | Agregar suavizado EMA(3) al oscilador final | Menos ruido, señales más limpias |
| C3 | Umbral ±0.1 en lugar de cero | Evita falsas señales en cruce débil |
| C4 | DMI sin amplificación por ADX | Simplificar componente de fuerza |

---

## Estado

- [x] Implementado en Pine Script → `test-hipotesis-c.pine`
- [x] Comparado visualmente con ejemplos (prueba-9)
- [ ] Calibración de pesos pendiente — señales no coinciden suficientemente con Compass
- [ ] Panel del oscilador visualizado
- [ ] Comparado con Compass Oscillator (indicador #2)
- [ ] Validado o descartado

## Notas de calibración

- Con defaults (EMA suavizado=3, umbral=0.1): muy pocas señales
- Con suavizado=1, umbral=0: demasiadas señales (cruces por ruido)
- Próximo paso: ajustar pesos de los componentes y/o agregar suavizado intermedio
- El transcript video-2 confirma los 4 factores pero no da detalles de implementación
