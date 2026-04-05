---
id: safeguard
title: Safeguard
sidebar_label: Safeguard
sidebar_position: 3
---

# Safeguard

El Safeguard es un filtro multi-timeframe que **valida** las señales Compass verificando que existan también en temporalidades superiores e inferiores.

## Cómo funciona

Cuando el Safeguard está activado, una señal solo se muestra si **coincide simultáneamente** en tres temporalidades:

- **H1** (1 hora)
- **H4** (4 horas)
- **Daily** (diario)

Si la señal existe en la temporalidad actual pero no en las otras dos, es filtrada y no se muestra.

## Visualización

Las señales Safeguard se diferencian visualmente de las señales normales:

| Señal | Color | Posición |
|-------|-------|----------|
| Compra Safeguard | Teal (verde azulado) | Posición absoluta |
| Venta Safeguard | Rojo | Posición absoluta |

## Cuándo usarlo

| Situación | Recomendación |
|-----------|--------------|
| Trading con alta seguridad | Activar — menos señales pero más confiables |
| Trading frecuente / scalping | Desactivar — más señales, actuar más rápido |
| Confirmar entrada importante | Activar temporalmente para validar la señal |

## Implementación técnica

Usa `request.security()` de Pine Script para obtener datos de las temporalidades H1, H4 y Daily, independientemente de la temporalidad actual del gráfico.

- **Default**: Desactivado
- **Timeframes fijos**: H1, H4, Daily (no configurables)
