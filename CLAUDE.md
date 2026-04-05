# Oracle Numeris Replica — Indicadores TradingView

## Descripción
Réplica funcional del paquete de indicadores "Oracle Numeris V.3.1" para TradingView, desarrollado en Pine Script v6.
Basado en ingeniería inversa visual (capturas de pantalla V.3.1 + guía oficial + videos de YouTube).

## Indicadores del paquete

| # | Indicador | Tipo | Archivo | Estado |
|---|-----------|------|---------|--------|
| 1 | **Oracle Numeris** | Overlay | `oracle_numeris.pine` | Documentado, sin código |
| 2 | Oracle Oscillator | Panel inferior | `oracle_oscillator.pine` | Sin documentar |
| 3 | Oracle Volume Profile | Overlay | `oracle_volume_profile.pine` | Sin documentar |

## Stack
- **Lenguaje:** Pine Script v6
- **Plataforma:** TradingView

## Documentación
- `docs/oracle-numeris/inputs.md` — Parametría: 41 inputs, 35+ outputs visuales, datos no confirmados
- `docs/oracle-numeris/funcional.md` — Documento funcional: qué hace cada módulo, cómo se visualiza, lógica interna, estrategia de uso
- `docs/oracle-numeris/images/` — Capturas de pantalla del indicador original
- `docs/oracle-numeris/videos-youtube/` — Transcripciones de 2 videos de YouTube

## Fases de desarrollo — Oracle Numeris (indicador #1)

Los módulos marcados ⚠️ no están en V.3.1 pero se implementan como opcionales desactivables.

| Fase | Módulos | Inputs | Estado |
|------|---------|--------|--------|
| 1 | Estructura base + Medias Móviles (MA1/2/3) + Color de EMAS Standard | 10 | Pendiente |
| 2 | Señales Oracle (compra/venta) + Take Profit (3 niveles) | 8 | Pendiente |
| 3 | Safeguard (señales multi-timeframe con `request.security()`) | (usa inputs fase 2) | Pendiente |
| 4 | Soporte/Resistencia (suave + fuerte) + Perfil de Volumen | 11 | Pendiente |
| 5 | Fibonacci automático (10 inputs) | 10 | Pendiente |
| 6 | Tabla de Status multi-timeframe | 1 | Pendiente |
| 7 | Velas en Tendencia (Bar Color, 7 colores) | 1 | Pendiente |
| 8 | Alertas (Once Per Bar Close) | — | Pendiente |
| ⚠️ Opt-A | ADX visual (puntitos tendencia fuerte) | 1 | Pendiente |
| ⚠️ Opt-B | Bollinger Bands (período 20) | 2 | Pendiente |
| ⚠️ Opt-C | Pivotes + líneas S/R derivadas | 3 | Pendiente |
| ⚠️ Opt-D | MA4 (rojo, desactivada) + HH/HL/LH/LL | 3+0 | Pendiente |

### Detalle por fase

**Fase 1 — Medias Móviles:** MA1 (EMA 20, activada por defecto), MA2 (EMA 50, desactivada), MA3 (EMA 200, desactivada). Cada una con toggle, tipo (EMA/SMA/WMA) y período. Coloración dinámica verde/rojo según dirección de precio (5 slots de color para MA1, 3 para MA2/MA3). Input adicional "Color de EMAS Standard" (bool, default `false`).

**Fase 2 — Señales + TP:** Señales Oracle como labels con texto "Comprar" (verde, debajo) y "Vender" (magenta, encima). TP1/TP2/TP3 desactivados por defecto, porcentajes configurables (2.5%, 5%, 10%).

**Fase 3 — Safeguard:** Filtra señales validando que coincidan en H1, H4 y Daily simultáneamente (timeframes fijos). Señales teal (compra) y rojo (venta) en posición Absoluto. Usa `request.security()`.

**Fase 4 — S/R + Perfil de Volumen:** "Soporte y Resistencia Suave" (timeframe actual) y "Soporte y Resistencia Fuerte" (timeframes altos) como líneas de longitud variable (longitud = importancia del nivel). Outputs: Soporte 1, Resistencia 1, Soporte 2, Resistencia 2. Perfil de Volumen integrado: POC, área de valor, Rango Visible/Fijo, posición derecha.

**Fase 5 — Fibonacci:** Input "Activar Fibonacci" (default `false`). Lookback **150 períodos** ("Periodos para el Fibonacci"). Niveles: 0, 0.236, 0.382✅, 0.5, 0.618✅, 0.786, 1.00 (no existe 1.618). Toggle individual por nivel + "Máximo y Mínimo" (activa outputs "Fibonacci Bajo" rojo y "Fibonacci Alto" verde). Cada nivel tiene 2 outputs: label y línea.

**Fase 6 — Tabla de Status:** Tabla con filas Trend/Current/4H/Day/Week, columna "Signals". Fila "Trend" muestra "Bull Market"/"Bear Market". Textos en inglés. Colores: verde oscuro (Bullish), rojo (Bearish), azul oscuro (headers).

**Fase 7 — Velas en Tendencia:** Bar Color con 7 slots de color (Color 0–6). Condiciones de cada color sin confirmar. Implementar con `barcolor()`.

**Fase 8 — Alertas:** Configurar alertas para señales Oracle y Safeguard con "Once Per Bar Close". Condiciones: "1. Alerta de Compra" y (probable) "2. Alerta de Venta".

## Datos no confirmados
- Fórmula exacta de señales Oracle (combina momentum + direccionalidad + fuerza + volumen)
- Coloración dinámica de MAs — condición exacta de cada slot de color (MA1: 5 slots, MA2/MA3: 3 slots)
- "Color de EMAS Standard" — qué esquema de color aplica exactamente
- Bar Color — condición de cada uno de los 7 colores (Color 0–6)
- Outputs S/R — colores exactos de Resistencia 1, Soporte 2, Resistencia 2 (solo Soporte 1 = gris está confirmado)
- Parámetros internos del ADX (módulo opcional ⚠️ — período/umbral desconocido)
- Multiplicador de Bollinger (módulo opcional ⚠️ — probablemente 2.0)

## Convenciones
- Pine Script v6 (`//@version=6`)
- Todo parametrizable vía `input()`
- Comentarios en español
- Cada fase delimitada con bloques de comentarios claros
- Validar compilación antes de entregar cada fase
- Nombres de variables en snake_case
- Inputs agrupados por fase/módulo
