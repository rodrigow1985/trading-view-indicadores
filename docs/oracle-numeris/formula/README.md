# Oracle Numeris — Hipótesis de Fórmula de Señales

Ingeniería inversa de la lógica de compra/venta del Oracle Numeris.

## Qué sabemos con certeza

Del video-2 (minuto 8:25), el propio creador describe:
> "mira temas de momento, direccionalidad, fuerza, volumen"

Los 4 factores son:

| Factor | Descripción |
|--------|-------------|
| **Momentum** | Dirección y velocidad del movimiento de precio |
| **Direccionalidad** | Hacia dónde va el precio (tendencia) |
| **Fuerza** | Qué tan fuerte es esa tendencia |
| **Volumen** | Confirmación por volumen de transacciones |

## Qué observamos en los ejemplos visuales

De las imágenes `*-example-*.jpg`:

- Los "Comprar" aparecen cuando el RSI (panel medio, ejemplo 3 y 4) está en mínimos locales
- Los "Vender" aparecen cuando el RSI está en máximos locales
- El MACD (panel inferior) cruza hacia arriba cerca de cada "Comprar"
- Existen zonas sin señales durante precio lateral → hay un filtro de fuerza activo
- Las señales pueden aparecer y desaparecer durante la vela (el indicador recalcula en tiempo real)
- Pueden aparecer señales consecutivas del mismo tipo (3-4 "Vender" seguidos)

## Hipótesis documentadas

| Archivo | Hipótesis | Complejidad | Estado |
|---------|-----------|-------------|--------|
| [hipotesis-a.md](hipotesis-a.md) | AND de 4 condiciones independientes | Baja | Por probar |
| [hipotesis-b.md](hipotesis-b.md) | Score ponderado normalizado con umbral | Media | Por probar |
| [hipotesis-c.md](hipotesis-c.md) | Oscilador custom que cruza cero | Alta | Por probar |

## Orden de prueba recomendado

1. **Hipótesis A** — implementar primero por ser la más simple. Si el patrón visual se parece, ajustar parámetros.
2. **Hipótesis B** — si A genera demasiadas señales falsas o muy pocas.
3. **Hipótesis C** — si el comportamiento de aparecer/desaparecer durante la vela no se replica con A o B.
