---
id: instalacion
title: Instalación en TradingView
sidebar_label: Instalación
sidebar_position: 2
---

# Instalación en TradingView

## Opción A — Desde el código Pine Script

1. Abrí TradingView y accedé al **Pine Editor** (ícono `</>` en la barra inferior)
2. Borrá el contenido por defecto
3. Copiá el código desde la sección [Código Pine Script](/codigo/pine-script)
4. Pegalo en el editor
5. Hacé click en **Save** (guardá con un nombre, ej: "Oracle Numeris v3.1")
6. Hacé click en **Add to chart**

:::tip
Si ya tenés una versión anterior cargada, primero removela del gráfico antes de agregar la nueva.
:::

## Opción B — Desde Invite-Only Scripts

Si adquiriste acceso al indicador original:

1. En TradingView, andá a **Indicators** (o Indicadores)
2. En la sección **Invite-only scripts**, buscá **Oracle Numeris by Tienda Cripto**
3. Hacé click → **Add to chart**

## Configuración inicial recomendada

Una vez cargado el indicador, abrí los ajustes (ícono ⚙️ sobre el indicador en el gráfico):

| Ajuste | Valor recomendado | Motivo |
|--------|------------------|--------|
| MA1 (EMA 20) | Activada | Referencia de tendencia corta |
| MA2 (EMA 50) | Desactivada | Activar si operás swing |
| MA3 (EMA 200) | Desactivada | Activar para confirmar macro tendencia |
| Safeguard | Desactivado | Activar si querés menos señales pero más confiables |
| Fibonacci | Desactivado | Activar para niveles de retroceso automáticos |

## Configuración de alertas

Para recibir notificaciones al cierre de vela:

1. Click derecho sobre el indicador → **Add alert**
2. En **Condition**, seleccioná el indicador y la alerta deseada (ej: "Alerta de Compra")
3. En **Trigger**, elegí **Once Per Bar Close**
4. Configurá las notificaciones (app, email, sonido)

:::warning
No tomes la señal como definitiva hasta que la vela cierre. Durante la formación de la vela, la señal puede aparecer y desaparecer.
:::
