# Oracle Numeris — Parametría (Inputs, Estilos, Visibilidad)

Referencia técnica de las 3 pestañas de configuración del indicador Oracle Numeris. Para la descripción funcional de cada módulo, ver `funcional.md`.

**Versión:** Oracle Numeris V.3.1

**Fuentes:**
- Capturas: `images/3_0/*.jpg` (fuente principal — V.3.1)
- Guía oficial: `guia-practica/ORACLE NUMERIS _ Guia de uso del indicador.pdf`
- Video 1: `videos-youtube/video-1.md`
- Video 2: `videos-youtube/video-2.md`

---

## Pestaña 1: Entradas de datos

### 1. SEÑALES DE COMPRA Y VENTA

| Input | Tipo | Default | Opciones | Notas |
|-------|------|---------|----------|-------|
| Usar Señales | `input.bool` | `true` | — | Activa/desactiva las señales de compra y venta |
| Tipo de Señales | `input.string` | `"Usar Señales Oracle"` | `"Usar Señales Oracle"`, `"Usar Safeguard"` | Alterna entre señales estándar y el modo Safeguard |

### 2. TAKE PROFIT

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| TP1 | `input.bool` | `false` | Activa nivel de take profit 1 |
| TP2 | `input.bool` | `false` | Activa nivel de take profit 2 |
| TP3 | `input.bool` | `false` | Activa nivel de take profit 3 |

### 3. PORCENTAJES TP

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| TP1 % | `input.float` | `2.5` | Porcentaje para take profit 1 |
| TP2 % | `input.float` | `5` | Porcentaje para take profit 2 |
| TP3 % | `input.float` | `10` | Porcentaje para take profit 3. En `inputs-3.jpg` aparece como 50 (modificado por usuario); default real en `inputs-1.jpg` |

### 4. MEDIA MOVIL 1

| Input | Tipo | Default | Opciones | Notas |
|-------|------|---------|----------|-------|
| MA 1 | `input.bool` | `true` | — | Activa/desactiva la media móvil 1 |
| Tipo | `input.string` | `"EMA"` | `"EMA (Exponential Moving Average)"`, `"SMA (Simple Moving Average)"`, `"WMA (Weighted Moving Average)"` | Tipo de media móvil |
| MA 1 (período) | `input.int` | `20` | — | Período de la media móvil 1 |

### 5. MEDIA MOVIL 2

| Input | Tipo | Default | Opciones | Notas |
|-------|------|---------|----------|-------|
| MA 2 | `input.bool` | `false` | — | Desactivada por defecto. Confirmado en `inputs-completo.jpg` |
| Tipo | `input.string` | `"EMA"` | `"EMA (Exponential Moving Average)"`, `"SMA (Simple Moving Average)"`, `"WMA (Weighted Moving Average)"` | Mismo selector que MA 1 |
| MA 2 (período) | `input.int` | `50` | — | Confirmado en `inputs-completo.jpg` |

### 6. MEDIA MOVIL 3

| Input | Tipo | Default | Opciones | Notas |
|-------|------|---------|----------|-------|
| MA 3 | `input.bool` | `false` | — | Desactivada por defecto. Confirmado en `inputs-completo.jpg` |
| Tipo | `input.string` | `"EMA"` | `"EMA (Exponential Moving Average)"`, `"SMA (Simple Moving Average)"`, `"WMA (Weighted Moving Average)"` | Mismo selector que MA 1 y 2 |
| MA 3 (período) | `input.int` | `200` | — | Confirmado en `inputs-completo.jpg` |

### 7. COLOR DE MEDIAS

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| Color de EMAS Standard | `input.bool` | `false` | Activa el esquema de colores estándar para las EMAs. Confirmado en `inputs-completo.jpg` |

### 8. MEDIA MOVIL 4 ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

| Input | Tipo | Default | Opciones | Notas |
|-------|------|---------|----------|-------|
| MA 4 | `input.bool` | `false` | — | Desactivada por defecto |
| Tipo | `input.string` | `"EMA"` | `"EMA (Exponential Moving Average)"`, `"SMA (Simple Moving Average)"`, `"WMA (Weighted Moving Average)"` | Mismo selector que MA 1-3 |
| MA 4 (período) | `input.int` | *(desconocido)* | — | No visible en capturas disponibles |

### 9. MODULOS DE SOPORTE Y RESISTENCIA

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| Soporte y Resistencia Suave | `input.bool` | `false` | Niveles S/R de la temporalidad actual. Nombre confirmado en `inputs-completo.jpg` |
| Soporte y Resistencia Fuerte | `input.bool` | `false` | Niveles S/R de temporalidades más altas. Nombre confirmado en `inputs-completo.jpg` |

> El tooltip (confirmado en `inputs-3.jpg`) describe: "Soportes y resistencias 1 nos marcan niveles del precio importantes de la temporalidad actual, soportes y resistencias 2 nos marcan niveles del precio importantes de temporalidades mas altas." — El tooltip usa "1" y "2" para describirlos pero los nombres reales de los inputs son **Suave** y **Fuerte**.

### 10. PERFIL DE VOLUMEN

Módulo integrado dentro del Oracle Numeris (además de existir como indicador separado Oracle Volume Profile). Confirmado en `inputs-completo.jpg`.

| Input | Tipo | Default | Opciones | Notas |
|-------|------|---------|----------|-------|
| Perfil de Volumen | `input.bool` | `false` | — | Activa el perfil de volumen. Tooltip: "Nos indica la cantidad de operaciones que se negocian en diferentes precios. Ayuda a identificar zonas con gran interés del activo, lo que puede identificar áreas de soporte y resistencia." |
| Point of Control | `input.bool` | `false` | — | Muestra el nivel de mayor volumen negociado |
| Area | `input.int` | `75` | — | Porcentaje del área de valor (Value Area) |
| High | `input.bool` | `false` | — | Muestra el nivel alto del área de valor |
| Low | `input.bool` | `false` | — | Muestra el nivel bajo del área de valor |
| Tipo de Rango | `input.string` | `"Rango Visible"` | `"Rango Fijo"`, `"Rango Visible"` | Confirmado en `inputs-7.jpg` |
| Numero de Filas | `input.int` | `100` | — | Cantidad de filas del perfil |
| Posición | `input.string` | `"Derecha"` | — | Posición del perfil en el gráfico |
| Compensación | `input.int` | `20` | — | Desplazamiento horizontal del perfil. Nombre confirmado en `inputs-completo.jpg` |

### 11. FIBONACCI

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| Activar Fibonacci | `input.bool` | `false` | Activa el módulo de Fibonacci automático. Nombre y default confirmados en `inputs-completo.jpg` |
| Periodos para el Fibonacci | `input.int` | `150` | Lookback para calcular máximo/mínimo. Confirmado en `inputs-completo.jpg` |
| Máximo y Mínimo | `input.bool` | `false` | Muestra los puntos de máximo y mínimo. Nombre confirmado en guía oficial (pág. 8). Corresponde a outputs "Fibonacci Bajo" y "Fibonacci Alto". **Nota:** el nombre del input es "Máximo y Mínimo", no "Fibonacci Alto y Bajo" (esos son los nombres de los outputs en Estilos) |
| Nivel 0 | `input.bool` | `false` | Muestra el nivel 0% |
| Nivel 0.236 | `input.bool` | `false` | Muestra el nivel 23.6% |
| Nivel 0.382 | `input.bool` | `true` | Muestra el nivel 38.2% |
| Nivel 0.5 | `input.bool` | `false` | Muestra el nivel 50%. Default confirmado en guía oficial (pág. 8) |
| Nivel 0.618 | `input.bool` | `true` | Muestra el nivel 61.8%. Default confirmado en guía oficial (pág. 8) |
| Nivel 0.786 | `input.bool` | `false` | Muestra el nivel 78.6%. Default confirmado en guía oficial (pág. 8) |
| Nivel 1.00 | `input.bool` | `false` | Muestra el nivel 100%. Nombre exacto "Nivel 1.00" y default confirmados en guía oficial (pág. 8) |

> **Nota:** Todos los defaults de niveles Fibonacci confirmados visualmente en guía oficial (pág. 8). El nivel 1.618 **no existe** — los niveles van solo hasta 1.00.

### 12. SEÑALES DE ADX ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| ADX | `input.bool` | `true` | Activa/desactiva la visualización de señales ADX. Tooltip: "Nos indica que la tendencia del activo es fuerte" |

### 13. TABLA DE STATUS

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| On / Off | `input.bool` | `false` | Muestra/oculta tabla de status multi-timeframe. Tooltip: "Esta tarjeta externa te permite ver la tendencia del activo en diferentes temporalidades." Confirmado en `inputs-4.jpg` |

### 14. PIVOTES ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| Periodo de Pivotes | `input.int` | `10` | Lookback para el cálculo de pivotes |
| Mostrar Pivotes | `input.bool` | `false` | Muestra los puntos de pivote |
| Mostrar Soporte y Resistencia de Pivotes | `input.bool` | `false` | Muestra líneas S/R derivadas de pivotes |

### 15. BOLLINGER BANDS ⚠️

> ⚠️ **No visible en V.3.1** — presente en versiones anteriores. Se mantiene documentado para implementación como módulo opcional desactivable.

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| Bandas de Bollinger | `input.bool` | `false` | Activa/desactiva las bandas de Bollinger |
| Periodos de Bandas | `input.int` | `20` | Período para el cálculo. Multiplicador probablemente fijo en 2.0 (sin input visible) |

### 16. VELAS EN TENDENCIA

| Input | Tipo | Default | Notas |
|-------|------|---------|-------|
| Coloreado de Velas | `input.bool` | `false` | Colorea las velas según la tendencia. Tooltip: "Nos indica los posibles cambios de tendencia a través de diferentes colores sobre las velas japonesas." Confirmado en `inputs-5.jpg` |

---

## Pestaña 2: Estilo

Outputs visuales del indicador, en orden. Fuente principal: `estilos-completo.jpg` y `estilos-opciones-combos.jpg` (V.3.1).

Ubicaciones disponibles (confirmadas en `estilos-opciones-combos.jpg`): Encima de la barra, Debajo de la barra, Parte superior, Parte inferior, Absoluto.

#### Señales Oracle y Safeguard

Las señales se renderizan como **cajas de label con texto** ("Comprar" / "Vender"), no como shapes simples. Confirmado en `signals-buy-sell-example.jpg`.

| # | Output | Color | Ubicación | Fuente |
|---|--------|-------|-----------|--------|
| 1 | Compra | Verde | Debajo de la barra | Señal Oracle — `estilos-completo.jpg` |
| 2 | Venta | Magenta/Rosa | Encima de la barra | Señal Oracle — `estilos-completo.jpg` |
| 3 | Compra | Teal/Cyan | Absoluto | Señal Safeguard — `estilos-completo.jpg` |
| 4 | Venta | Rojo | Absoluto | Señal Safeguard — `estilos-completo.jpg` |

> Los 2 pares de señales siempre existen; el dropdown "Tipo de Señales" controla cuál par genera datos.

#### Take Profit

| # | Output | Ubicación | Fuente |
|---|--------|-----------|--------|
| 5 | Take Profit Txt 1 Long | Encima de la barra | `estilos-completo.jpg` |
| 6 | Take Profit Txt 2 Long | Encima de la barra | `estilos-completo.jpg` |
| 7 | Take Profit Txt 3 Long | Encima de la barra | `estilos-completo.jpg` |
| 8 | Take Profit Txt 1 Short | Debajo de la barra | `estilos-completo.jpg` |
| 9 | Take Profit Txt 2 Short | Debajo de la barra | `estilos-completo.jpg` |
| 10 | Take Profit Txt 3 Short | Debajo de la barra | `estilos-completo.jpg` |

#### Medias Móviles

Cada MA tiene múltiples slots de color para implementar la coloración dinámica (verde alcista / rojo bajista). Confirmado en `estilos-completo.jpg`.

| # | Output | Colores | Notas |
|---|--------|---------|-------|
| 11 | Media Móvil 1 | **5 colores** (Color 0–4) | MA1 tiene más estados de color que MA2/3 |
| 12 | Media Móvil 2 | **3 colores** (Color 0–2) | — |
| 13 | Media Móvil 3 | **3 colores** (Color 0–2) | — |
| 14 | Media Móvil 4 ⚠️ | — | No visible en V.3.1 |

#### Soporte y Resistencia

Gap de outputs resuelto. Los 4 outputs confirmados en `estilos-completo.jpg`:

| # | Output | Color | Forma | Ubicación | Fuente |
|---|--------|-------|-------|-----------|--------|
| 15 | Soporte 1 | Gris | Círculo | Absoluto | `estilos-completo.jpg` |
| 16 | Resistencia 1 | — | Círculo | Absoluto | `estilos-completo.jpg` |
| 17 | Soporte 2 | — | Círculo | Absoluto | `estilos-completo.jpg` |
| 18 | Resistencia 2 | — | Círculo | Absoluto | `estilos-completo.jpg` |

#### Fibonacci

Cada nivel de Fibonacci tiene dos outputs: uno como label/marcador de precio y otro como línea horizontal. Confirmado en `estilos-completo.jpg`.

| # | Output | Notas |
|---|--------|-------|
| 19–25 | Nivel 0 … Nivel 1 (7 niveles) | Labels con marcador de precio |
| 26–32 | Nivel 0 … Nivel 1 (7 niveles) | Líneas en posición Absoluto |
| 33 | Fibonacci Bajo | Rojo — marca el mínimo del lookback |
| 34 | Fibonacci Alto | Verde — marca el máximo del lookback |

#### ADX ⚠️

> ⚠️ No visible en V.3.1. Se mantiene para implementación opcional.

| # | Output | Color | Forma | Ubicación | Fuente |
|---|--------|-------|-------|-----------|--------|
| 35 | Bull signal ADX | Verde lime | Círculo | Debajo de la barra | Versiones anteriores |
| 36 | Bear signal ADX | Rojo | Círculo | Encima de la barra | Versiones anteriores |

#### Higher Highs / Lower Lows ⚠️

> ⚠️ No visible en V.3.1. Se mantiene para implementación opcional.

| # | Output | Color | Forma | Ubicación |
|---|--------|-------|-------|-----------|
| 37 | HH (Higher High) | Verde oscuro | Triángulo ▽ | Encima de la barra |
| 38 | HL (Higher Low) | Verde oscuro | Triángulo △ | Debajo de la barra |
| 39 | LH (Lower High) | Rojo | Triángulo ▽ | Encima de la barra |
| 40 | LL (Lower Low) | Rojo | Triángulo △ | Debajo de la barra |

#### Pivotes ⚠️

> ⚠️ No visible en V.3.1. Se mantiene para implementación opcional.

| # | Output | Color | Forma |
|---|--------|-------|-------|
| 41 | Soporte Pivotes | Verde | Línea + scatter |
| 42 | Resistencia Pivotes | Rojo | Línea + scatter |

#### Bollinger Bands ⚠️

> ⚠️ No visible en V.3.1. Se mantiene para implementación opcional.

| # | Output | Color |
|---|--------|-------|
| 43 | Banda de Bollinger Superior | Gris/transparente |
| 44 | Banda de Bollinger Inferior | Gris/transparente |

#### Velas en Tendencia (Bar Color)

| # | Output | Colores | Notas |
|---|--------|---------|-------|
| 45 | Bar Color | **7 colores** (Color 0–6) | Confirmado en `estilos-completo.jpg`. En versiones anteriores eran 4 colores |

---

## Pestaña 3: Visibilidad

Configuración estándar de TradingView — controla en qué temporalidades se muestra el indicador. No requiere implementación en Pine Script.

---

## Resumen: Total de inputs por módulo

### Módulos activos en V.3.1

| Módulo | Inputs |
|--------|--------|
| Señales de Compra y Venta | 2 |
| Take Profit | 3 |
| Porcentajes TP | 3 |
| Color de Medias | 1 |
| Media Móvil 1 | 3 |
| Media Móvil 2 | 3 |
| Media Móvil 3 | 3 |
| Soporte y Resistencia | 2 |
| Perfil de Volumen | 9 |
| Fibonacci | 10 |
| Tabla de Status | 1 |
| Velas en Tendencia | 1 |
| **Total V.3.1** | **41** |

### Módulos de versiones anteriores (mantener para implementación opcional)

| Módulo | Inputs | Nota |
|--------|--------|------|
| Media Móvil 4 | 3 | No en V.3.1 |
| Señales de ADX | 1 | No en V.3.1 |
| Pivotes | 3 | No en V.3.1 |
| Bollinger Bands | 2 | No en V.3.1 |
| **Total módulos opcionales** | **9** | — |

---

## Datos no confirmados

| Item | Estado | Notas |
|------|--------|-------|
| Fórmula exacta de señales Oracle | Desconocido | Combina momentum + direccionalidad + fuerza + volumen |
| Parámetros internos del ADX | Desconocido | Genera 2 outputs (Bull/Bear). Sin período/umbral visible. Módulo no en V.3.1 |
| Multiplicador de Bollinger | Desconocido | Probablemente fijo en 2.0. Solo input de períodos (20). Módulo no en V.3.1 |
| MA4 período default | Desconocido | Módulo no en V.3.1. Período nunca visible en capturas |
| MA1 — significado de los 5 colores | Desconocido | 5 slots en estilos. Condición de cada estado sin confirmar |
| MA2/MA3 — significado de los 3 colores | Desconocido | 3 slots en estilos. Condición sin confirmar |
| Color de EMAS Standard — lógica | Desconocido | Qué esquema de color aplica cuando está activado |
| Bar Color — condición de cada color | Desconocido | 7 colores (Color 0–6). Condición de cada uno sin confirmar |
| Outputs S/R — colores exactos | Parcial | Soporte 1 es gris. Colores de Resistencia 1, Soporte 2, Resistencia 2 sin confirmar |
| Safeguard — timeframes | **Confirmado** | H1 + H4 + Daily (fijos). Señal válida solo cuando coincide en los 3. Usa `request.security()` |
| Tabla de Status — implementación | **Confirmado** | `table` de Pine Script (no aparece como plot en Estilos) |
| Nivel 1.618 | **No existe** | Confirmado: niveles solo hasta 1.00 |
