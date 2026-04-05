# Oracle Numeris — Documento Funcional

Descripción funcional del indicador Oracle Numeris: qué hace cada módulo, cómo se visualiza en el gráfico, lógica interna y estrategia de uso.

**Fuentes:**
- Capturas: `images/*.jpg`
- Video 1: `videos-youtube/video-1.md` — Tutorial de estrategia swing trading
- Video 2: `videos-youtube/video-2.md` — Explicación detallada del indicador
- Parametría: `inputs.md`

---

## Qué es Oracle Numeris

Es un "super indicador" que agrupa múltiples indicadores técnicos en uno solo, simplificando visualmente el gráfico. Internamente analiza: **momentum, direccionalidad, fuerza y volumen**.

### Características clave
- Las señales de compra/venta pueden **aparecer y desaparecer** durante la formación de la vela. Solo son definitivas cuando la vela cierra.
- Funciona en cualquier activo (crypto, acciones, forex) y en cualquier timeframe.
- Funciona con TradingView gratuito (excepto Volume Profile que requiere Premium).
- Se recomienda usar las alertas configuradas con "Once Per Bar Close" para no tomar señales prematuras.

### Paquete completo (3 indicadores)

| # | Indicador | Tipo | Para qué sirve |
|---|-----------|------|-----------------|
| 1 | **Oracle Numeris** | Overlay | Indicador principal: señales, EMAs, S/R, Fibonacci, ADX, Bollinger, pivotes |
| 2 | Oracle Oscillator | Panel inferior | Oscilador que usa volumen y volatilidad. Muestra fuerza/dirección de tendencia (colores verde/rojo que se intensifican), señales de compraventa y divergencias alcistas/bajistas. Bueno para mercados laterales |
| 3 | Oracle Volume Profile | Overlay | Indicador **separado** (no módulo interno). Volumen lateral por nivel de precio con POC, área de valor configurable y rango visible. Requiere TradingView Premium |

> Este documento cubre el indicador #1.

---

## Temporalidades de uso

| Temporalidad | Uso típico | Tipo de operación |
|-------------|------------|-------------------|
| Weekly / Daily | Confirmar tendencia macro | Compras spot, hold |
| H4 / H1 | Trading activo | Swing trade, intradía, apalancado |

---

## Módulos funcionales

### 1. Señales de Compra y Venta

El módulo principal del indicador. Genera señales visuales de compra y venta basadas en análisis interno de múltiples factores.

#### Modo: Señales Oracle (normal)

Genera señales directamente en el timeframe actual combinando internamente:

| Factor | Descripción |
|--------|-------------|
| Momentum | Dirección y fuerza del movimiento de precio |
| Direccionalidad | Probablemente basado en ADX/DMI |
| Fuerza | Intensidad de la tendencia |
| Volumen | Confirmación por volumen |

> No conocemos la fórmula exacta. El indicador combina estos factores y genera señal cuando la combinación es favorable.

**Visualización en el gráfico:**

```
                    ┌─ Venta (magenta) ─ encima de la barra
     ╔══════╗      │
     ║ Vela ║ ─────┤
     ╚══════╝      │
                    └─ Compra (verde) ─ debajo de la barra
```

**Comportamiento importante:** Las señales pueden aparecer y desaparecer mientras la vela se está formando. Solo son definitivas al cierre de la vela. Por eso se recomienda configurar alertas con "Once Per Bar Close".

#### Modo: Safeguard (filtrado)

Suaviza las señales Oracle para **minimizarlas y dejar solo las prioritarias**. Internamente usa multi-timeframe: valida que la señal también exista en una temporalidad superior y una inferior.

```
    H1   ──┐
    H4   ──┼── Las 3 deben tener señal de compra (o venta) simultánea
    Daily ──┘
```

- Los timeframes son **fijos**: H1, H4 y Daily
- Resultado: **muchas menos señales pero de mayor calidad/seguridad**
- Definición oficial: "suavizado de señales para minimizar y dejar las prioritarias"
- Internamente usa `request.security()` para consultar H1 y Daily desde cualquier timeframe activo
- Las señales Safeguard se muestran en posición "Absoluto" con colores distintos:

```
    ■ Compra Safeguard: Teal/Cyan (posición Absoluto)
    ■ Venta Safeguard: Rojo (posición Absoluto)
```

---

### 2. Take Profit (TP)

Muestra 3 niveles de take profit calculados como porcentaje desde el precio de la señal.

**Visualización en el gráfico:**

```
    TP3 Long (+10%) ──── "Take Profit Txt 3 Long" (encima)
    TP2 Long (+5%)  ──── "Take Profit Txt 2 Long" (encima)
    TP1 Long (+2.5%) ─── "Take Profit Txt 1 Long" (encima)
    ═══ Señal de Compra ═══
    TP1 Short (-2.5%) ── "Take Profit Txt 1 Short" (debajo)
    TP2 Short (-5%)  ─── "Take Profit Txt 2 Short" (debajo)
    TP3 Short (-10%) ─── "Take Profit Txt 3 Short" (debajo)
```

Los porcentajes son configurables (defaults: 2.5%, 5%, 10%). Cada nivel tiene un toggle independiente.

---

### 3. Medias Móviles

V.3.1 tiene **3 medias móviles** activas. MA4 existía en versiones anteriores y se mantiene en la implementación como módulo opcional desactivable.

**Configuración por defecto (V.3.1):**

| MA | Toggle | Tipo | Período | Slots de color | Notas |
|----|--------|------|---------|----------------|-------|
| MA 1 | `true` (activa) | EMA | 20 | 5 colores | Única activa por defecto |
| MA 2 | `false` | EMA | 50 | 3 colores | Desactivada por defecto |
| MA 3 | `false` | EMA | 200 | 3 colores | Desactivada por defecto |
| MA 4 ⚠️ | `false` | EMA | *(desconocido)* | — | No en V.3.1. Módulo opcional |

**Coloración dinámica:** En estilos, MA1 tiene 5 slots de color y MA2/MA3 tienen 3 cada una. Las MAs cambian de color dinámicamente según la dirección del precio (verde alcista / rojo bajista). Condición exacta de cada slot sin confirmar.

**Input "Color de EMAS Standard":** toggle adicional (default `false`) que activa un esquema de colores estándar para las EMAs. Lógica exacta sin confirmar.

**Uso en la estrategia:**
- Solo MA1 (EMA 20) está activa por defecto
- Si el precio está por encima de las MAs → tendencia alcista confirmada
- Los cruces entre MAs pueden indicar cambios de tendencia

---

### 4. Soporte y Resistencia

Dos módulos de S/R con nombres confirmados en `inputs-completo.jpg`:

| Input | Fuente de datos | Importancia |
|-------|-----------------|-------------|
| **Soporte y Resistencia Suave** | Temporalidad actual | Niveles menores, más frecuentes |
| **Soporte y Resistencia Fuerte** | Temporalidades más altas | Niveles más importantes, menos frecuentes |

**Visualización en el gráfico:** los niveles S/R se muestran como líneas de **longitud variable**. La longitud indica importancia: a mayor longitud, más importante y más difícil de romper es ese nivel de precio.

```
    ────────────  Resistencia importante (línea larga)
    ────  Resistencia menor (línea corta)
    ═══════════════════════ precio
    ────  Soporte menor (línea corta)
    ────────────  Soporte importante (línea larga)
```

> El usuario del video-2 recomienda cambiar todos los colores a **gris** porque "una resistencia se transforma en soporte y viceversa". Los niveles S/R coinciden con zonas de volumen lateral (visible con Oracle Volume Profile).

---

### 5. Perfil de Volumen

Módulo integrado dentro del Oracle Numeris (además de existir como indicador separado Oracle Volume Profile). Confirmado en `inputs-completo.jpg` (V.3.1).

**Descripción:** Muestra la cantidad de operaciones negociadas a diferentes niveles de precio. Identifica zonas de alto interés del activo que actúan como soporte o resistencia. Tooltip oficial: *"Nos indica la cantidad de operaciones que se negocian en diferentes precios. Ayuda a identificar zonas con gran interés del activo, lo que puede identificar áreas de soporte y resistencia."*

**Parámetros clave:**
- `Perfil de Volumen` — activa el módulo (default: `false`)
- `Point of Control` — muestra el nivel de mayor volumen (default: `false`)
- `Area` — porcentaje del área de valor (default: `75`)
- `Tipo de Rango` — `"Rango Visible"` (default) o `"Rango Fijo"`
- `Posición` — `"Derecha"` (default)
- `Compensación` — desplazamiento horizontal (default: `20`)

---

### 6. Fibonacci automático

Calcula automáticamente niveles de Fibonacci sobre el máximo y mínimo de un lookback configurable (default: **150 períodos**, input "Periodos para el Fibonacci"). El módulo se activa con "Activar Fibonacci" (default: `false`). No requiere dibujo manual.

**Niveles disponibles:**

| Nivel | Uso típico |
|-------|------------|
| 0 (0%) | Base del movimiento |
| 0.236 (23.6%) | Retroceso superficial |
| 0.382 (38.2%) | Retroceso moderado |
| 0.5 (50%) | Retroceso medio |
| 0.618 (61.8%) | Retroceso profundo (golden ratio) |
| 0.786 (78.6%) | Retroceso casi completo |
| 1 (100%) | Tope del movimiento |

> El nivel 1.618 no existe. La guía oficial (pág. 8) confirma que los niveles van solo hasta 1.00.

**Visualización en el gráfico:**

```
    ─── Fibonacci Alto (verde) ──── máximo del lookback
    - - - - Nivel 1 (100%)
    - - - - Nivel 0.786
    - - - - Nivel 0.618  ← golden ratio
    - - - - Nivel 0.5
    - - - - Nivel 0.382
    - - - - Nivel 0.236
    - - - - Nivel 0 (0%)
    ─── Fibonacci Bajo (rojo) ──── mínimo del lookback
```

Cada nivel tiene un toggle individual. "Fibonacci Bajo" (rojo) y "Fibonacci Alto" (verde) marcan los extremos del cálculo y se activan con el input **"Máximo y Mínimo"** (default: `false`). Los outputs en la pestaña Estilos aparecen como "Fibonacci Bajo" y "Fibonacci Alto", pero el nombre del input en Entradas es "Máximo y Mínimo".

---

### 7. Señales de ADX ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

Indica visualmente cuando la tendencia del activo es fuerte. Se muestra como puntitos en el gráfico ("parece Navidad" según video-1).

**Tooltip del indicador original:** "Nos indica que la tendencia del activo es fuerte. Cada vez que aparezca un punto en el gráfico significa que aumenta la posibilidad de que se genere una tendencia genuina."

**Visualización en el gráfico:**

```
    ● Bear signal ADX (rojo, encima de la barra)
    ╔══════╗
    ║ Vela ║
    ╚══════╝
    ● Bull signal ADX (verde lime, debajo de la barra)
```

- No tiene inputs de período ni umbral — usa valores internos fijos
- Genera 2 outputs separados: Bull (alcista) y Bear (bajista)
- Es una confirmación extra de que la tendencia es genuina
- Útil para validar señales de compra/venta antes de operar

---

### 8. Higher Highs / Lower Lows (HH/HL/LH/LL) ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

Marca en el gráfico la estructura de mercado: máximos y mínimos sucesivos.

**Visualización en el gráfico:**

```
                  HH (▽ verde, encima)
                 /
    precio ────/
              /           LH (▽ rojo, encima)
    HL (△ verde, debajo)  /
                         /
              precio ───/
                          LL (△ rojo, debajo)
```

| Output | Significado | Color | Forma | Ubicación |
|--------|-------------|-------|-------|-----------|
| HH | Higher High (máximo más alto) | Verde oscuro | ▽ | Encima |
| HL | Higher Low (mínimo más alto) | Verde oscuro | △ | Debajo |
| LH | Lower High (máximo más bajo) | Rojo | ▽ | Encima |
| LL | Lower Low (mínimo más bajo) | Rojo | △ | Debajo |

- **Tendencia alcista:** secuencia de HH + HL
- **Tendencia bajista:** secuencia de LH + LL
- **Cambio de tendencia:** cuando la secuencia se rompe
- No tiene input dedicado en Entradas — solo toggle de visibilidad en la pestaña Estilos

---

### 9. Tabla de Status

Tabla visual que muestra la tendencia en múltiples temporalidades simultáneamente. Estructura confirmada en guía oficial (pág. 8).

**Estructura real (confirmada):**

```
    ┌──────────┬────────────┐
    │          │  Signals   │  ← encabezado de columna
    ├──────────┼────────────┤
    │  Trend:  │ Bull Market│  ← fila adicional (no es Bullish/Bearish)
    │ Current: │  Bullish   │
    │    4H:   │  Bearish   │
    │   Day:   │  Bullish   │
    │  Week:   │  Bullish   │
    └──────────┴────────────┘
```

**Detalles de implementación:**
- Los textos están en **inglés** (Signals, Trend, Current, 4H, Day, Week, Bull Market, Bullish, Bearish)
- La fila **"Trend"** muestra "Bull Market" / "Bear Market" — es distinta de las filas de temporalidad
- Colores de celdas: verde oscuro (Bullish), rojo (Bearish), azul oscuro (headers)
- Se renderiza como `table` de Pine Script (no aparece en la lista de plots de la pestaña Estilos)
- Internamente usa `request.security()` para consultar 4H, Daily y Weekly

---

### 10. Pivotes ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

Detecta puntos de pivote (máximos y mínimos anteriores significativos) y puede dibujar líneas de soporte/resistencia derivadas.

**Visualización en el gráfico:**

```
         ●          ●       ← puntos de pivote (máximos)
        / \        / \
    ───/   \──────/   \───  ← precio
               ●            ← punto de pivote (mínimo)

    ════════════════════════ ← Resistencia Pivotes (rojo, línea + scatter)
    ════════════════════════ ← Soporte Pivotes (verde, línea + scatter)
```

El lookback (default: 10 períodos) determina cuántas barras atrás se buscan pivotes. Tiene 3 controles: período, mostrar puntos, y mostrar líneas S/R derivadas.

---

### 11. Bollinger Bands ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

Bandas de Bollinger estándar con período configurable (default: 20).

**Visualización en el gráfico:**

```
    ~~~~~~~~ Banda Superior (gris/transparente)
         ╔══╗
    ─────╣  ╠───────── precio entre bandas
         ╚══╝
    ~~~~~~~~ Banda Inferior (gris/transparente)
```

- Multiplicador probablemente fijo en 2.0 (estándar) — no hay input visible
- "Si se sale el precio para abajo puede ir para arriba y si se sale para arriba puede ir para abajo" (video-1)
- Genera 2 outputs: Banda Superior e Inferior

---

### 12. Velas en Tendencia (Bar Color)

Colorea las barras/velas del gráfico según la tendencia detectada. Tooltip: *"Nos indica los posibles cambios de tendencia a través de diferentes colores sobre las velas japonesas."*

En V.3.1 el output Bar Color tiene **7 slots de color** (Color 0–6), confirmado en `estilos-completo.jpg`. Versiones anteriores tenían 4 colores.

| Color | Significado probable |
|-------|---------------------|
| Color 0 | Verde lime — tendencia alcista fuerte |
| Color 1 | Rojo — tendencia bajista |
| Color 2 | Gris — sin tendencia / neutral |
| Color 3–6 | *(condiciones sin confirmar)* |

> La condición exacta de cada color no está confirmada. Se implementa con `barcolor()`.

---

## Estrategia de uso recomendada

Extraída de video-1 y video-2.

### Para compra (long)

```
    1. ✅ Señal de compra del Oracle Numeris activa
    2. ✅ Precio por encima de EMA lenta y EMA de tendencia
         (defaults: EMA 20/55/200 — video-1 usa EMA 50/200 personalizados)
    3. ✅ ADX mostrando puntitos (tendencia fuerte) o oscilador confirmando
    4. ✅ Zona de soporte fuerte cercana
    5. ✅ Esperar cierre de vela antes de ejecutar
```

### Para venta (short)
- Mismas condiciones invertidas

### Gestión de riesgo

| Parámetro | Valor recomendado |
|-----------|-------------------|
| Stop loss | Debajo del último soporte |
| Take profit | Usar TP1, TP2, TP3 configurados |
| Ratio riesgo/beneficio | Mínimo 1:3 |

---

## Relaciones entre módulos

```
    Señales Oracle ──────────┐
         │                   │
         ├── ADX confirma ───┤
         │   fuerza          │
         │                   ├──→ Decisión de entrada
    Safeguard ───────────────┤
    (multi-timeframe)        │
         │                   │
    S/R + Fibonacci ─────────┘
    (zonas clave)

    Tabla de Status ──→ Contexto multi-temporalidad
    Bollinger ────────→ Zonas de sobrecompra/sobreventa
    HH/HL/LH/LL ─────→ Estructura de mercado
    Bar Color ────────→ Confirmación visual de tendencia
    Pivotes ──────────→ Niveles históricos de referencia
    TP1/TP2/TP3 ──────→ Gestión de salida
```
