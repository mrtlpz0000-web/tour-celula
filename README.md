# Central Celular — El motor de una célula muscular

Tour virtual interactivo para Biología de 2º de Bachillerato (Martí y Gabriel).
Explica cómo una **fibra muscular esquelética** obtiene, almacena y usa la energía
(① almacén de reservas → ② citosol → ③ mitocondria) y qué ocurre cuando falla el
almacén (**enfermedad de McArdle**).

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `index.html` | La página. Necesita la carpeta `assets/` al lado. |
| `tour-celula-completo.html` | La misma página con las imágenes dentro: **un solo archivo para entregar**. |
| `assets/` | Las 13 imágenes. Si añadís `assets/creditos.txt`, sus créditos aparecen en la página. |
| `herramientas/generar_completo.py` | Regenera `tour-celula-completo.html` tras cualquier cambio: `python3 herramientas/generar_completo.py` |

## Cómo presentarlo en clase
1. Doble clic en `tour-celula-completo.html` (o en `index.html`). Funciona sin internet.
2. Pulsa **🖥️ Modo exposición** (pantalla completa y letra más grande). `Esc` sale de la pantalla completa.
3. Pantalla 1: **▶ Iniciar tour** y avanza con **Siguiente ▶**. Prueba **Paseo largo / Sprint**.
4. Pulsa **⚠️ Ir a la Sala del Apagón**, activa la mutación y recorre los 6 niveles (también con ↑ ↓).
5. Termina con el quiz **🎓 ¿Has entendido la central?**

## Guardar como PDF (2 páginas A4 apaisadas)
Pulsa **🖨️ Imprimir / PDF** en el pie de página (o `Ctrl+P`) → Destino: **Guardar como PDF** →
activa **Gráficos de fondo** en «Más ajustes» → Guardar.

## Mover los puntos de la célula
Al principio del `<script>` de `index.html` está el objeto `HOTSPOTS` con las posiciones en %
(`x` desde la izquierda, `y` desde arriba). `ZONAS` controla los brillos del selector de intensidad.
Después de cambiar algo, regenera el archivo completo.
