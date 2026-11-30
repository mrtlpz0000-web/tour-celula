# PROMPT PARA CLAUDE CODE — "Central Celular: tour por el motor de una célula muscular"

## 0. Quién soy y qué necesito

Somos Martí y Gabriel, alumnos de 2º de Bachillerato (Biología, Madrid). Tenemos que entregar un trabajo de clase en pareja:
un **"Tour Virtual por el Motor de la Célula"** para un museo de ciencias imaginario. Quiero que me
construyas una **experiencia web interactiva, original y muy visual** (no una presentación típica)
que explique cómo una **célula animal** obtiene, almacena y usa la energía.

Escribe todo el contenido en **español de España**, claro para el público general de un museo, pero
con un nivel científico de 2º de Bachillerato.

---

## 1. Lo que exige el enunciado (obligatorio)

- Presentación interactiva o diagrama digital de **una o dos páginas/pantallas**.
- Célula eucariota animal → usaremos una **fibra muscular esquelética** (célula animal alargada,
  con varios núcleos, llena de mitocondrias, gránulos de glucógeno y gotas de grasa).
- **Tres partes clave de la célula en el metabolismo energético.** Para cada una:
  1. Nombre + dibujo sencillo + ubicación en la célula.
  2. Función principal (clara y breve).
  3. Cómo participa en el metabolismo energético.
- **Un "fallo"** en uno de estos orgánulos/procesos y cómo afecta a la salud del organismo.
- Fácil de entender y visualmente atractivo, "como para un público general de museo".

### Rúbrica (nivel Excelente) — el diseño debe garantizar los 10 puntos
| Criterio | Puntos | Qué exige para "Excelente" |
|---|---|---|
| Orgánulos | 4 | Identifica los tres y explica funciones y rol energético de forma **precisa y detallada, con comprensión profunda**. |
| Fallo | 4 | Ejemplo pertinente, explicación **detallada y bien fundamentada**, que **conecte el nivel molecular con el macroscópico**. |
| Presentación | 2 | Muy clara, concisa, visualmente atractiva; diagramas que apoyan la explicación de forma didáctica. |

**Tensión a resolver:** el público es general, pero la rúbrica pide profundidad. Solución obligatoria:
**dos capas de lectura** en cada parada → "Lo esencial" (2-3 frases sencillas, siempre visibles) y
"Para curiosos / Modo experto" (desplegable con el detalle científico completo de la ficha del apartado 4).

---

## 2. Concepto creativo

**Nombre de la exposición:** "CENTRAL CELULAR — El motor de una célula muscular"
(puedes proponer un nombre mejor en el plan).

**Idea:** el visitante entra en una fibra muscular de una persona que está haciendo ejercicio. La célula
se presenta como una **central de energía**. El visitante sigue el viaje de una **molécula de glucosa**
(la imagen `assets/glucosa-personaje.png` que os damos) desde el almacén hasta convertirse en ATP, que
hace contraerse al músculo.

> **IMPORTANTE — IMÁGENES:** todas las ilustraciones las ponemos nosotros en la carpeta `assets/`
> (lista completa en el apartado 3bis). **No dibujes ni generes ilustraciones** (ni SVG de orgánulos, ni
> personajes, ni dibujos de la célula). Tu trabajo es montar la experiencia con nuestras imágenes y
> añadir solo **elementos de interfaz**: puntos clicables, brillos, flechas, marcos, iconos sencillos,
> el contador de ATP y la gráfica del apartado de McArdle.

### Pantalla 1 — "La Central" (una sola pantalla, sin scroll largo)
- De fondo, la imagen grande `assets/celula-muscular.png` (la fibra muscular). Encima de ella, en las
  posiciones correctas, coloca los elementos interactivos.
- **Tres paradas numeradas que brillan** sobre la imagen: ① Almacén de reservas → ② Citosol →
  ③ Mitocondria. Sus posiciones se definen con porcentajes en un objeto de configuración fácil de
  editar, para que yo pueda moverlas si no caen en el sitio exacto.
- Botón **"Iniciar tour"**: la glucosa viaja animada de una parada a otra; en cada parada se abre un
  panel (tarjeta lateral o modal) con: nombre, su imagen ampliada, "📍 Dónde está", "⚙️ Qué hace",
  "⚡ Su papel en la energía", y el desplegable "Para curiosos".
- También se puede explorar libremente haciendo clic en cada parada.
- **Contador de ATP** visible ("Energía producida"): +2 en la glucólisis, +~30 en la mitocondria,
  para que se vea la diferencia de rendimiento.
- **Selector de intensidad del ejercicio** (interactivo, muestra comprensión profunda):
  - *Paseo / ejercicio suave y largo* → se iluminan las gotas de grasa y la mitocondria
    (β-oxidación + respiración aeróbica, mucho ATP, lento).
  - *Sprint / esfuerzo máximo* → se ilumina el glucógeno y el citosol; el piruvato se desvía a
    **lactato** (fermentación láctica): poco ATP pero muy rápido, sin esperar al oxígeno.
- Pequeño "mito desmontado": las agujetas NO son cristales de ácido láctico.
- Al final del tour: el ATP llega a las miofibrillas y el músculo se contrae (animación sencilla), con la
  frase que cierra el círculo: *"Por eso respiras: el O₂ que inhalas acaba en la mitocondria y el CO₂
  que exhalas sale de ella."*
- Botón destacado: **"⚠️ Ir a la Sala del Apagón"** → Pantalla 2.

### Pantalla 2 — "Sala del Apagón: cuando falla el almacén" (enfermedad de McArdle)
- Interruptor **"Activar la mutación"**. Al activarlo, la escena muestra qué pasa en una persona con
  enfermedad de McArdle que empieza a correr.
- **Zoom por niveles (lo más importante para la rúbrica):** una "escalera" o barra de zoom con 6 niveles
  que el visitante recorre, y en cada uno se ve la consecuencia del nivel anterior:
  1. 🧬 **Gen** (ADN) → 2. 🔧 **Proteína/enzima** → 3. 🍬 **Reservas y citosol** →
  4. 🔋 **Célula sin ATP** → 5. 💪 **Músculo/riñón** → 6. 🧍 **Persona**.
  Cada nivel usa su imagen de `assets/` (ver apartado 3bis).
- **Línea de tiempo del ejercicio** (0 → 15 min) con una gráfica sencilla de "ATP disponible en el
  músculo": cae en los primeros minutos (dolor, calambres, contracturas) y **se recupera hacia los
  ~10 minutos** ("segundo aliento") cuando la sangre trae glucosa y ácidos grasos a las mitocondrias.
  La gráfica es ilustrativa: indícalo con una nota ("esquema cualitativo, no datos reales").
- Comparativa lado a lado "Célula sana / Célula con McArdle" (glucógeno que se usa vs. glucógeno que
  se acumula).
- Cierre: qué pueden hacer los pacientes (ejercicio aeróbico moderado y regular) y la idea clave:
  *"Un solo cambio en el ADN → una enzima que no funciona → un almacén lleno que no se puede abrir."*

### Extras opcionales (solo si no complican)
- Pequeño **quiz de salida** de 3 preguntas ("¿Has entendido la central?").
- **Botón "Modo exposición"**: pantalla completa, letra más grande, para presentarlo en clase.

---

## 3. Requisitos técnicos

- Un archivo `index.html` (HTML + CSS + JS dentro) que carga las imágenes de `assets/` y funciona
  **abriéndolo con doble clic, sin internet y sin servidor**. Sin frameworks ni CDNs: HTML/CSS/JavaScript
  puros.
- **Al terminar, genera además `tour-celula-completo.html`**: la misma página con las imágenes
  incrustadas dentro del archivo (base64), para poder entregar **un solo archivo** sin carpetas.
- **Imágenes:** usa solo las de `assets/`. No dibujes ilustraciones ni descargues imágenes de internet.
  Si falta alguna imagen de la lista, pon un recuadro gris con el nombre del archivo que falta y avísame.
- Las "dos páginas" = dos pantallas (`#central` y `#apagon`) con navegación entre ellas. Cada una debe
  caber en una pantalla de portátil (1366×768) sin scroll largo; el detalle va en paneles desplegables.
- **Diseño:** estética de museo de ciencias moderno (fondo oscuro tipo "interior celular" con colores
  vivos y contrastados, o claro tipo infografía; elige uno y sé coherente). Código de colores fijo por
  parada (p. ej. ámbar = reservas, azul = citosol, naranja/rojo = mitocondria) que se repita en todo.
  Tipografía del sistema, grande y legible. Etiquetas superpuestas sobre las imágenes.
- Animaciones suaves (CSS/`requestAnimationFrame`), y respeta `prefers-reduced-motion`.
- **Accesible:** navegable con teclado, `aria-label` en los elementos interactivos, texto alternativo
  (`alt`) en todas las imágenes, contraste suficiente.
- **Responsive:** que se vea bien en móvil (las paradas pasan a lista vertical si hace falta).
- **Versión imprimible / PDF:** con `@media print`, que al imprimir salgan **2 páginas A4 apaisadas**
  (Pantalla 1 con las tres paradas desplegadas en resumen + Pantalla 2 con la cadena gen→persona).
  Es mi plan B por si el profesor quiere un archivo estático.
- Pie de página discreto: "Tour virtual — Biología 2º Bachillerato — Martí y Gabriel" + sección
  "Fuentes" (apartado 5) + "Créditos de imágenes" (lee el archivo `assets/creditos.txt` si existe).

---

## 3bis. Imágenes que hay en `assets/`

Estos son los nombres de archivo que usaremos (pueden ser `.png` o `.jpg`; acepta cualquiera de los dos).
**Obligatorias** = sin ellas la página no se entiende. **Opcionales** = si están, úsalas; si no, la sección
funciona solo con texto e iconos.

| Archivo | Qué muestra | Dónde se usa | |
|---|---|---|---|
| `celula-muscular` | Fibra muscular en corte: miofibrillas, núcleos, mitocondrias, glucógeno y gotas de grasa | Fondo de la Pantalla 1 | Obligatoria |
| `glucosa-personaje` | Personaje de la glucosa (mejor con fondo transparente) | Guía del tour | Obligatoria |
| `reservas` | Gránulos de glucógeno y/o gotas lipídicas | Parada ① | Obligatoria |
| `citosol-glucolisis` | Citosol o esquema de la glucólisis (glucosa → 2 piruvatos) | Parada ② | Obligatoria |
| `mitocondria` | Mitocondria con sus partes (membranas, crestas, matriz) | Parada ③ | Obligatoria |
| `glucogeno-molecula` | Estructura ramificada del glucógeno | "Para curiosos" ① | Opcional |
| `mitocondria-microscopio` | Foto real de microscopio electrónico | "Para curiosos" ③ | Opcional |
| `cadena-respiratoria` | Cadena de electrones y ATP-sintasa | "Para curiosos" ③ | Opcional |
| `musculo-contraccion` | Músculo o persona contrayendo el músculo | Final del tour | Opcional |
| `adn` | ADN / gen | Nivel 1 McArdle | Obligatoria |
| `enzima` | Enzima / proteína | Nivel 2 McArdle | Obligatoria |
| `rinon` | Riñón | Nivel 5 McArdle | Opcional |
| `persona-ejercicio` | Persona corriendo o subiendo escaleras | Nivel 6 McArdle | Obligatoria |

Para los niveles 3 y 4 de McArdle reutiliza `reservas` y `citosol-glucolisis` (con un filtro o marca que
indique "bloqueado"). Si hay en `assets/` imágenes con otros nombres, dime cuáles son y pregúntame
dónde van.

### Lo que hay realmente en cada imagen (ya revisadas) y cómo usarlas

Todas están en `assets/` en formato `.jpg` y ya están optimizadas. Abre cada una para comprobarlo.

- **`celula-muscular.jpg`** (1672×941, horizontal): render realista de una fibra muscular abierta. Se ven
  miofibrillas (cilindros rojos estriados), núcleos (morados, a la izquierda), mitocondrias (óvalos
  naranjas con crestas), gránulos de glucógeno (racimos de puntitos amarillos) y gotas lipídicas (esferas
  amarillas brillantes). Posiciones aproximadas para los puntos interactivos (en % de ancho, % de alto;
  **compruébalas mirando la imagen y ajústalas**):
  - ① Reservas: glucógeno ≈ (30 %, 34 %) y gota lipídica ≈ (20 %, 54 %) / (94 %, 26 %)
  - ② Citosol: espacio translúcido entre miofibrillas ≈ (63 %, 60 %)
  - ③ Mitocondria: ≈ (52 %, 35 %) o (41 %, 53 %)
  - Núcleo (solo etiqueta, no es parada) ≈ (23 %, 27 %)
  Coloca estas posiciones en un objeto de configuración `HOTSPOTS` al principio del script.
- **`glucosa-personaje.jpg`**: personaje hexagonal azul claro con cara, brazos y zapatillas, y un círculo
  rojo arriba a la derecha. **Tiene fondo blanco (no transparente)**: sobre fondo oscuro, muéstralo
  dentro de una "burbuja" o insignia circular clara para que no se vea el recuadro blanco.
- **`reservas.jpg`**: **foto real de microscopio electrónico** de una fibra muscular. Los puntitos negros
  son **gránulos de glucógeno**, muy abundantes en la zona oscura de abajo; las zonas grises lisas son
  miofibrillas y los óvalos grises, mitocondrias. Explícalo en el pie de la imagen ("Así se ve de verdad:
  cada puntito negro es un gránulo de glucógeno").
- **`citosol-glucolisis.jpg`**: interior de una célula en tonos verde/turquesa (citosol con un núcleo y
  complejos de proteínas). **No contiene el esquema de la glucólisis.** Usa la imagen como fondo de la
  parada ② y construye encima, como elemento de interfaz, un **esquema animado de la glucólisis**
  con cajas y flechas: Glucosa (6C) → [10 reacciones] → 2 Piruvato (3C), +2 ATP, +2 NADH, y la
  bifurcación del piruvato (→ mitocondria con O₂ / → lactato en el sprint).
- **`mitocondria.jpg`**: dibujo de una mitocondria con etiquetas **en inglés** (Outer membrane, Inner
  membrane, Cristae, Matrix, Intermembrane space, Ribosomes, Mitochondrial DNA). Añade al lado una
  leyenda de traducción al español y señala con puntos dónde ocurre cada paso (Krebs y β-oxidación en
  la matriz; cadena respiratoria y ATP-sintasa en las crestas/membrana interna; protones en el espacio
  intermembranoso).
- **`mitocondria-microscopio.jpg`**: foto real de microscopio electrónico de una mitocondria (se ven
  perfectamente las crestas). Para "Para curiosos" ③, con pie "Mitocondria real vista al microscopio
  electrónico".
- **`cadena-respiratoria.jpg`**: esquema detallado en inglés de los complejos I-V de la membrana interna
  (NADH deshidrogenasa, succinato deshidrogenasa, coenzima Q-citocromo c reductasa, citocromo c oxidasa,
  ATP sintasa), con el bombeo de H⁺ al espacio intermembranoso, ½O₂ → H₂O y ADP + Pi → ATP. Para
  "Para curiosos" ③, con leyenda breve en español. No hace falta explicar cada complejo.
- **`glucogeno-molecula.jpg`**: estructura ramificada del glucógeno, leyenda en inglés (enlaces α-1,4,
  α-1,6, extremos no reductores, glucogenina). Para "Para curiosos" ①, con leyenda en español.
- **`adn.jpg`**: doble hélice de ADN en 3D (fondo blanco). Nivel 1 de McArdle.
- **`enzima.jpg`**: modelo de cintas de **una proteína cualquiera (no es la miofosforilasa)**. Úsala en el
  nivel 2 con el pie "Representación de una enzima (imagen ilustrativa)". No digas que es la miofosforilasa.
- **`persona-ejercicio.jpg`**: figura humana corriendo, con esqueleto y zonas iluminadas en amarillo.
  Nivel 6 de McArdle.
- **`musculo-contraccion.jpg`**: brazo levantando una mancuerna con el bíceps en rojo y una flecha
  amarilla. Final del tour de la Pantalla 1 ("el ATP hace que el músculo se contraiga").
- **`rinon.jpg`**: riñón en corte (fondo blanco). Nivel 5 de McArdle (mioglobina → riñón).

Varias imágenes tienen **fondo blanco**: preséntalas dentro de tarjetas claras con bordes redondeados
para que encajen en un diseño de fondo oscuro.

**Créditos:** si `assets/creditos.txt` no existe, pon en "Créditos de imágenes" el texto "Imágenes
obtenidas de internet con fines educativos" y avísame para completarlo.

---

## 4. FICHA CIENTÍFICA (usa SOLO esta información; no inventes datos)

> Si necesitas un dato que no está aquí, **pregúntame** antes de añadirlo.

### La célula elegida: fibra muscular esquelética
- Célula animal eucariota, muy alargada y con varios núcleos. Su interior está ocupado por
  **miofibrillas** (proteínas actina y miosina) que se contraen gastando ATP.
- Tiene muchísimas mitocondrias: **el número de mitocondrias depende de las necesidades energéticas**
  de la célula (las células que gastan mucha energía, como las musculares, tienen muchas).
- El músculo solo guarda ATP para unos segundos de esfuerzo: tiene que fabricarlo continuamente.
- **ATP** (adenosín trifosfato): nucleótido energético; al romperse por hidrólisis los enlaces entre sus
  grupos fosfato se libera la energía que usa la célula. Es la "moneda energética".

### Parada ① — Almacén de reservas: gránulos de glucógeno y gotas lipídicas
- **Qué son:** *inclusiones citoplasmáticas*, acúmulos de material en el citosol **sin membrana**.
- **Dónde:** dispersos por el citosol, entre las miofibrillas y cerca de las mitocondrias.
- **Glucógeno:** polisacárido de reserva de las células animales (sobre todo hígado y músculo).
  Cadenas de glucosa unidas por enlaces **α(1→4)** con ramificaciones **α(1→6) cada 8-12** glucosas
  (más ramificado que el almidón vegetal). Se guarda la glucosa en forma de polímero porque la glucosa
  libre alteraría la presión osmótica de la célula.
- **Gotas lipídicas:** **triacilglicéridos** (glicerina + 3 ácidos grasos). Más energía por gramo:
  **9 kcal/g** frente a 4 kcal/g de glúcidos y proteínas → los animales almacenan energía sobre todo
  en forma de grasa (más energía con menos peso).
- **Función principal:** almacenar combustible para cuando la célula lo necesite.
- **Papel energético:**
  - Cuando el músculo necesita energía, la enzima **glucógeno fosforilasa** (en el músculo se llama
    *miofosforilasa*) rompe los enlaces α(1→4) de los extremos y libera **glucosa-1-fosfato**; la
    **α(1→6) glucosidasa** corta las ramificaciones. La glucosa-1-fosfato pasa a glucosa-6-fosfato y
    entra directamente en la glucólisis.
  - **Dato experto:** el glucógeno del músculo es solo para el propio músculo (no puede liberar glucosa a
    la sangre); el del hígado sí la libera a la sangre para todo el cuerpo.
  - Las grasas se rompen (lipasas) en glicerina + ácidos grasos; los **ácidos grasos** van a la
    mitocondria (β-oxidación). Son el combustible preferido en el ejercicio suave y largo.

### Parada ② — Citosol (hialoplasma): donde se rompe la glucosa
- **Qué es:** el medio líquido del citoplasma, entre la membrana plasmática y la nuclear: **70-80 % agua**
  + 20-30 % de sustancias disueltas (iones, glúcidos, lípidos, proteínas, nucleótidos...). Lo atraviesa
  el citoesqueleto y en él flotan los orgánulos.
- **Función principal:** es el lugar donde ocurren muchas reacciones del metabolismo (glucólisis,
  fermentaciones, síntesis de proteínas en los ribosomas...).
- **Papel energético — glucólisis:**
  - **1 glucosa (6 C) → 2 piruvatos (3 C)**, en una cadena de 10 reacciones catalizadas por enzimas.
  - Balance neto: **2 ATP + 2 NADH** por glucosa. **No necesita oxígeno** (es rápida pero rinde poco).
  - Dato experto: si la glucosa viene del glucógeno (como glucosa-1-fosfato) el balance es de 3 ATP,
    porque se ahorra el ATP del primer paso.
  - **NADH:** coenzima que transporta electrones (forma reducida del NAD⁺); llevará esos electrones a la
    mitocondria.
- **El cruce de caminos del piruvato:**
  - **Con oxígeno suficiente** → entra en la mitocondria (respiración celular, mucho ATP).
  - **En un esfuerzo máximo** (sprint), el oxígeno no llega a tiempo → **fermentación láctica** en el
    citosol: piruvato → **lactato**. Así se regenera el NAD⁺ y la glucólisis puede seguir dando ATP
    rápido unos segundos más.
  - **Mito desmontado:** las agujetas no se deben a "cristales de ácido láctico"; el lactato se elimina
    o se reutiliza en poco tiempo. Las agujetas se deben a pequeñas lesiones en las fibras musculares.

### Parada ③ — Mitocondria: la central eléctrica
- **Dónde:** muchas, entre las miofibrillas y bajo la membrana. Forma alargada/cilíndrica.
- **Estructura (etiquetas superpuestas sobre la imagen `mitocondria`):**
  - **Membrana externa:** con porinas (canales) → muy permeable.
  - **Espacio intermembranoso:** se acumulan protones (H⁺).
  - **Membrana interna:** forma **crestas** (pliegues que aumentan la superficie). Impermeable a casi
    todo. Contiene la **cadena de transporte de electrones** y las **ATP-sintasas**.
  - **Matriz:** ~50 % agua; enzimas del ciclo de Krebs y de la β-oxidación; **ADN mitocondrial circular**
    propio y **mitorribosomas** (parecidos a los de bacterias).
- **Función principal:** producir la mayor parte del ATP de la célula mediante la **respiración celular**,
  degradando completamente los combustibles hasta CO₂ y H₂O usando O₂.
- **Papel energético, paso a paso (cada paso señalado en su sitio de la imagen):**
  1. **Descarboxilación oxidativa (matriz):** piruvato → **acetil-CoA** + CO₂ + NADH (la coenzima A
     transporta el grupo acetilo).
  2. **β-oxidación (matriz):** los ácidos grasos se trocean en acetil-CoA + electrones (NADH, FADH₂).
  3. **Ciclo de Krebs (matriz):** el acetil-CoA se oxida del todo → **CO₂** (el que exhalamos) + NADH +
     FADH₂ + un poco de ATP.
  4. **Cadena de transporte de electrones (membrana interna):** NADH y FADH₂ ceden sus electrones; al
     pasar por la cadena, se bombean **protones al espacio intermembranoso**. El aceptor final de los
     electrones es el **O₂**, que forma **H₂O** (por eso necesitamos respirar).
  5. **ATP-sintasa (fosforilación oxidativa):** los protones vuelven a la matriz a través de la ATP-sintasa
     (como el agua que mueve la turbina de una presa) y su paso fabrica ATP.
- **Rendimiento:** la respiración completa de una glucosa da unos **36-38 ATP** según los libros de texto
  clásicos (las estimaciones actuales hablan de ~30-32). Comparar visualmente con los 2 ATP de la
  glucólisis sola: **unas 15 veces más**. *(Muestra "~30-38 ATP" y una nota con esta aclaración.)*
- **Curiosidades (modo experto):** el ADN mitocondrial **se hereda por vía materna**; la **teoría
  endosimbiótica** (Lynn Margulis) propone que las mitocondrias fueron bacterias aeróbicas englobadas por
  otra célula hace unos 1500 millones de años (prueba: ADN circular, ribosomas tipo bacteria, doble
  membrana, se dividen por bipartición).

### El "fallo": enfermedad de McArdle (glucogenosis tipo V)
Encaja perfecto porque afecta a la **parada ①** y deja sin combustible a la **②** y a la **③**.

| Nivel | Qué pasa |
|---|---|
| 🧬 Gen | Mutación en las dos copias del gen **PYGM** (cromosoma 11). Herencia **autosómica recesiva**: los portadores de una sola copia no tienen síntomas. |
| 🔧 Proteína | La enzima **miofosforilasa** (glucógeno fosforilasa del músculo) no funciona. Solo afecta al músculo: la enzima del hígado es otra versión y funciona bien. |
| 🍬 Reservas | El músculo **no puede romper su glucógeno**: no se libera glucosa-1-fosfato y el glucógeno se acumula. |
| 🔋 Citosol / célula | Al empezar a moverse o en esfuerzos intensos, la **glucólisis se queda sin combustible**, no se produce lactato y **falta ATP**. |
| 💪 Músculo | **Fatiga precoz, dolor, calambres y contracturas** en los primeros minutos. Si se fuerza, las fibras se rompen (**rabdomiólisis**) y liberan a la sangre **mioglobina** y la enzima creatina quinasa (CK). |
| 🫘 Riñón | La mioglobina se filtra en la orina → **orina oscura** (rojo-marrón); en casos graves puede dañar los riñones. |
| 🧍 Persona | **Intolerancia al ejercicio** (subir escaleras deprisa, correr, cargar peso). Suele empezar en la infancia, pero a menudo se diagnostica tarde. |

- **"Segundo aliento" (second wind):** si la persona baja el ritmo o descansa un poco, tras unos
  **~10 minutos** puede seguir haciendo ejercicio moderado con mucho menos dolor: el aumento del riego
  sanguíneo trae al músculo **glucosa de la sangre** (que viene del hígado) y **ácidos grasos**, que
  las mitocondrias sí pueden usar. Este fenómeno es característico de la enfermedad y **es la prueba de
  que todo el sistema está conectado**: si un camino falla, la célula depende de los otros.
- **Frecuencia:** enfermedad rara, aprox. **1 de cada 100.000 personas**; en España se han estimado
  cifras de ~1 de cada 140.000.
- **Manejo:** el ejercicio aeróbico **moderado y regular** mejora la tolerancia al esfuerzo; se evitan
  los esfuerzos máximos o mantenidos; tomar algo de azúcar antes del ejercicio puede ayudar
  (siempre con supervisión médica).
- Conexión con mis temas: gen (ácidos nucleicos) → enzima (proteínas) → glucógeno (glúcidos) →
  orgánulos (organización celular).

---

## 5. Fuentes (para la sección "Fuentes" de la página)
- Apuntes de clase de Biología 2º Bachillerato (temas 2, 3, 5, 6 y 7), Raúl Alba, raulalba.com.es.
- MedlinePlus Genetics — *Glycogen storage disease type V*: https://medlineplus.gov/genetics/condition/glycogen-storage-disease-type-v/
- GeneReviews (NCBI) — *Glycogen Storage Disease Type V*: https://www.ncbi.nlm.nih.gov/books/NBK1344/
- NORD — *Glycogen Storage Disease Type V*: https://rarediseases.org/rare-diseases/glycogen-storage-disease-type-v/
- Clínica Universidad de Navarra — *Enfermedad de McArdle*: https://www.cun.es/diccionario-medico/terminos/enfermedad-mcardle

---

## 6. Cómo quiero que trabajes

1. **Antes de programar:**
   - Mira la carpeta `assets/` (abre cada imagen para ver qué muestra) y dime qué imágenes de la lista
     del apartado 3bis están, cuáles faltan y si alguna no encaja con lo que debería mostrar.
   - Preséntame un plan breve: estructura de las dos pantallas, estilo visual (paleta y ambiente en
     3-4 líneas, a juego con nuestras imágenes) y qué interacciones vas a incluir.
   - **Espera a que te dé el OK.**
2. Construye por fases y enséñame el resultado de cada una:
   - Fase 1: estructura + imagen de la célula con los puntos interactivos + navegación entre pantallas.
   - Fase 2: las tres paradas con sus paneles (Lo esencial + Para curiosos) y el tour animado.
   - Fase 3: contador de ATP y selector de intensidad.
   - Fase 4: Sala del Apagón (zoom por niveles, gráfica, comparativa).
   - Fase 5: pulido visual, accesibilidad, responsive y versión imprimible.
3. **Comprueba tu trabajo** al final de cada fase: si tienes un navegador disponible (por ejemplo
   Playwright), abre `index.html`, haz capturas a 1366×768 y a tamaño móvil, revísalas y corrige lo que se
   vea mal (textos cortados, solapamientos, contraste). Revisa la consola del navegador: cero errores.
4. **Revisión final contra la rúbrica**: hazme una tabla que diga, punto por punto del apartado 1, dónde
   se cumple cada requisito en la página. Revisa también que cada dato científico coincide con la ficha
   del apartado 4.
5. Al terminar, explícame en pasos sencillos:
   - cómo abrirlo y presentarlo en clase,
   - cómo **guardarlo como PDF** (la versión de 2 páginas),
   - cómo **publicarlo gratis con GitHub Pages** para tener un enlace que enviar al profesor.

**Prioridad si algo entra en conflicto:** 1) exactitud científica, 2) claridad para el público,
3) originalidad visual. El 80 % de la nota es contenido: un efecto bonito nunca puede tapar la explicación.
