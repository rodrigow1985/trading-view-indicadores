---
id: que-es
title: ¿Qué es Compass?
sidebar_label: ¿Qué es?
sidebar_position: 1
---

# ¿Qué es Compass?

> **Compass** /ˈkʌmpəs/ — *sustantivo*. Instrumento de navegación que combina múltiples referencias para determinar posición y dirección con precisión. Como la brújula del navegante, este indicador integra momentum, direccionalidad, fuerza y volumen para orientarte en cualquier mercado.

Compass V.3.1 es un paquete de indicadores para TradingView que genera **señales de compra y venta** basadas en la combinación de cuatro factores de mercado:

| Factor | Indicador base | Función |
|--------|---------------|---------|
| **Momentum** | RSI | Mide la velocidad del movimiento de precio |
| **Direccionalidad** | MACD | Detecta la dirección de la tendencia |
| **Fuerza** | ADX / DMI | Filtra mercados laterales |
| **Volumen** | SMA de volumen | Confirma el interés del mercado |

## Indicadores del paquete

El paquete está compuesto por tres indicadores complementarios:

### 1. Compass (overlay)
El indicador principal. Se superpone sobre el gráfico de precio y muestra:
- Señales de compra ("Comprar") en verde
- Señales de venta ("Vender") en magenta
- Medias móviles (EMA 20, 50, 200)
- Niveles de soporte y resistencia
- Take Profit en 3 niveles

### 2. Compass Oscillator (panel inferior)
Oscilador que muestra la fuerza y dirección de la señal en tiempo real. Complementa al indicador principal visualizando el estado interno del mercado.

### 3. Compass Volume Profile (overlay)
Perfil de volumen integrado. Muestra el Point of Control (POC) y las áreas de valor donde se concentró el mayor volumen histórico.

## Temporalidades recomendadas

| Temporalidad | Uso |
|---|---|
| Weekly / Daily | Confirmar tendencia, entradas spot o hold |
| H4 | Operativa principal con mayor frecuencia de señales |
| H1 | Trading intradía con filtro Safeguard activo |

## Características clave

- **Safeguard**: Filtra señales validando que coincidan en H1, H4 y Daily simultáneamente
- **Señales en tiempo real**: Aparecen y desaparecen mientras la vela se forma — solo son definitivas al cierre
- **Alertas**: Configurables con "Once Per Bar Close" para notificaciones por app, email o sonido
- **Compatibilidad**: Funciona en cualquier activo grafiable en TradingView (crypto, acciones, forex, etc.)
