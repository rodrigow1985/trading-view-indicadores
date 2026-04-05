---
id: soporte-resistencia
title: Soporte y Resistencia
sidebar_label: Soporte y Resistencia
sidebar_position: 4
---

# Soporte y Resistencia

El indicador calcula automáticamente niveles de soporte y resistencia en dos modalidades: **Suave** (timeframe actual) y **Fuerte** (timeframes altos).

## Modalidades

### Soporte y Resistencia Suave
Niveles calculados en la temporalidad actual del gráfico. Son más frecuentes y se adaptan a los movimientos de corto plazo.

### Soporte y Resistencia Fuerte
Niveles calculados en temporalidades superiores. Son menos frecuentes pero más significativos — actúan como soportes y resistencias de mayor peso.

## Outputs visuales

| Output | Color | Descripción |
|--------|-------|-------------|
| Soporte 1 | Gris | Nivel de soporte principal |
| Resistencia 1 | — | Nivel de resistencia principal |
| Soporte 2 | — | Nivel de soporte secundario |
| Resistencia 2 | — | Nivel de resistencia secundaria |

Los niveles se muestran como **líneas de longitud variable** — la longitud de la línea indica la importancia del nivel (más larga = más relevante).

## Cómo leerlos

- Una zona que fue resistencia puede convertirse en soporte al ser rota, y viceversa
- Los niveles coincidentes entre Suave y Fuerte son los más significativos
- Se complementan bien con el Perfil de Volumen (el POC suele coincidir con estos niveles)

:::tip Consejo del creador
El creador del indicador recomienda colorear todas las líneas en **gris** (en lugar de rojo/verde por defecto) ya que soporte y resistencia son intercambiables y el color diferenciado puede confundir.
:::

## Parámetros configurables

| Input | Descripción |
|-------|-------------|
| Activar Soporte/Resistencia Suave | Toggle |
| Activar Soporte/Resistencia Fuerte | Toggle |
| (varios inputs adicionales de sensibilidad) | Pendiente de confirmar |
