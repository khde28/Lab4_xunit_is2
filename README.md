# GUIÓN PARA VIDEO DE PRESENTACIÓN
## "Algoritmos Genéticos para Determinar el Ángulo Óptimo de Termas Solares en el Perú"
## Duración objetivo: 8–10 minutos

---

## ⏱️ SEGMENTO 1 — PORTADA E INTRODUCCIÓN (0:00 – 1:00)

**📺 EN PANTALLA:** Mostrar el PDF del INFORME.tex compilado, en la portada.

**🎙️ LEER:**
"Buenas tardes. Mi nombre es Edilson Bonet Mamani Yucra, estudiante de la
Escuela Profesional de Ciencia de la Computación de la Universidad Nacional
de San Agustín de Arequipa.

En este video presento la réplica completa de una tesis de Ingeniería
Mecatrónica, en la cual se aplican Algoritmos Genéticos para determinar el
ángulo de inclinación óptimo de tubos al vacío de termas solares en seis
ciudades del Perú: Trujillo, Piura, Iquitos, Tacna, Arequipa y Puno.

El objetivo fue reimplementar desde cero —sin usar ninguna librería de
Inteligencia Artificial ni de optimización— tanto el modelo matemático de
geometría solar, como el propio Algoritmo Genético. Además, propongo e
implemento una mejora original: un Algoritmo Memético que combina el AG con
una búsqueda local de la Sección Áurea. Veremos todo en detalle."

---

## ⏱️ SEGMENTO 2 — EL PROBLEMA Y EL DATASET (1:00 – 2:10)

**📺 EN PANTALLA:** Abrir el INFORME.tex o el PDF en la sección 2 "Descripción del problema". Mostrar la Tabla del dataset con coordenadas geográficas.

**🎙️ LEER:**
"El problema consiste en maximizar la energía solar anual recolectada por un
tubo al vacío, variando su ángulo de inclinación beta. Este problema es
unimodal, es decir, existe un único ángulo óptimo para cada ciudad.

El dataset que usamos contiene los datos geográficos exactos de seis ciudades
del Perú, tomados en la plaza de armas de cada una. Como se ve en esta tabla,
tenemos latitud, longitud y altitud. Nótese que ciudades cercanas al ecuador,
como Iquitos con menos 3.7 grados de latitud, tienen ángulos óptimos menores,
mientras que ciudades del sur, como Tacna con menos 18 grados, requieren
mayor inclinación para captar más sol durante el invierno austral.

Los parámetros físicos del tubo son fijos: diámetro interior 47 milímetros,
diámetro exterior 58 milímetros, longitud de 1.8 metros y separación entre
centros de 80 milímetros."

---

## ⏱️ SEGMENTO 3 — EL MODELO MATEMÁTICO EN CÓDIGO (2:10 – 3:30)

**📺 EN PANTALLA:** Abrir el archivo `modelo_solar.py`. Ir a la función `energia_anual_MJ` (línea ~265).

**🎙️ LEER:**
"Todo el modelo matemático está implementado en el archivo modelo_solar.py.
Este archivo implementa desde cero —usando únicamente el módulo math de
Python— las ecuaciones del modelo de radiación solar.

[Desplazarse hacia la parte de declaración de constantes, línea 35]

Aquí vemos las constantes físicas: la constante solar, los diámetros de los
tubos, y los factores de corrección de Hottel para la transmitancia
atmosférica en clima tropical, con valores r0 igual a 0.97 y r1 igual a 0.99,
tal como especifica la tesis.

[Ir a la función `energia_anual_MJ`, línea ~265]

Esta es la función objetivo que el Algoritmo Genético busca maximizar. Recibe
la latitud, altitud, el ángulo beta y la separación B, y devuelve la energía
anual en megajulios por metro. Internamente, itera los 365 días del año y
para cada día calcula la integral numérica de la potencia total captada,
usando la Regla de Simpson compuesta, implementada también manualmente.

[Mostrar la función `potencia_total_W`, línea ~220]

Esta función calcula la potencia en vatios para un instante dado del día.
Combina la radiación directa, que depende del coseno del ángulo de incidencia
y la función de aceptación angular del tubo, con la radiación difusa,
ponderada por el factor de forma geométrico."

---

## ⏱️ SEGMENTO 4 — EL AG ORIGINAL (3:30 – 4:40)

**📺 EN PANTALLA:** Abrir `ga_original.py`. Mostrar desde la línea 1 (docstring) hasta la línea 80 aproximadamente.

**🎙️ LEER:**
"El Algoritmo Genético original está en el archivo ga_original.py.
Este replica exactamente la configuración descrita en la tesis: población de
50 individuos, 15 generaciones, cruzamiento blend con alpha 0.5 y
probabilidad 0.7, mutación gaussiana con sigma del 10 por ciento del rango y
probabilidad 0.1, y reemplazo generacional puro sin elitismo.

[Mostrar la función `seleccion_torneo`, línea ~45]

La selección es por torneo: se eligen 3 individuos al azar y el de mayor
fitness pasa a la siguiente generación.

[Mostrar la función `cruzamiento_blend`, línea ~60]

El cruzamiento blend genera un hijo en el intervalo extendido alrededor de
ambos padres, controlado por alpha. Esto permite explorar más allá de los
límites de los padres, lo que es fundamental en optimización continua.

[Mostrar la función `mutacion_gaussiana`, línea ~70]

Y la mutación agrega un desplazamiento aleatorio gaussiano al ángulo del
individuo, lo que introduce diversidad para evitar quedarse atrapado en
mínimos locales."

---

## ⏱️ SEGMENTO 5 — LA MEJORA: ALGORITMO MEMÉTICO (4:40 – 6:00)

**📺 EN PANTALLA:** Abrir `ga_mejorado.py`. Mostrar el docstring al inicio (líneas 1-44), luego la función `busqueda_seccion_aurea` (líneas 56-78).

**🎙️ LEER:**
"Ahora viene la parte más importante: la mejora que propongo al algoritmo
original. Está implementada en ga_mejorado.py.

[Mostrar el docstring, líneas 1 a 44]

La justificación de la mejora es elegante: la propia tesis, en su sección
3.4.4, valida sus resultados de AG comparándolos contra la Búsqueda de la
Sección Áurea, un método de optimización unidimensional exacto. Yo tomé esa
misma herramienta y la integré DENTRO del propio ciclo evolutivo, creando un
Algoritmo Memético, una combinación de evolución global con búsqueda local.

La mejora tiene tres componentes:

Primero: ELITISMO. Los dos mejores individuos de cada generación siempre
sobreviven a la siguiente. El AG original, al usar reemplazo generacional puro,
puede perder buenas soluciones. Con elitismo, el mejor fitness nunca retrocede.

[Ir a la función `busqueda_seccion_aurea`, línea 56]

Segundo: REFINAMIENTO MEMÉTICO. Esta función implementa la Búsqueda de la
Sección Áurea. Cada 5 generaciones, se aplica esta búsqueda local en un
entorno pequeño alrededor del mejor individuo de la población, y si el
resultado refinado mejora el fitness, reemplaza al individuo directamente.
Esto acelera enormemente la convergencia.

[Ir a la función `run_ga`, mostrar la línea donde sigma se reduce]

Tercero: MUTACIÓN ADAPTATIVA. La desviación estándar sigma de la mutación
disminuye linealmente a lo largo de las generaciones: empieza grande para
explorar ampliamente, y termina pequeña para afinar con precisión."

---

## ⏱️ SEGMENTO 6 — EJECUCIÓN EN VIVO (6:00 – 7:15)

**📺 EN PANTALLA:** Abrir la terminal en la carpeta del proyecto. Ejecutar el siguiente comando:
```
python3 main.py TRUJILLO
```
Esperar a que termine y mostrar la salida en la terminal.

**🎙️ LEER:**
"Veamos ahora el código en ejecución. Voy a ejecutar el algoritmo para la
ciudad de Trujillo.

[Escribir el comando y presionar Enter. Mientras corre, continuar hablando:]

El programa está ejecutando el AG Original primero. Pueden ver generación por
generación cómo el mejor individuo, representado por el ángulo beta, converge
hacia su valor óptimo. El fitness —la energía anual en megajulios por metro—
sube rápidamente en las primeras generaciones y luego se estabiliza.

[Cuando termine, señalar la salida:]

El resultado final del AG Original es un ángulo beta de aproximadamente 4.95
grados, con una energía de 689 megajulios por metro.

Luego corre el AG Mejorado. Noten que el fitness promedio de la población
converge MUCHO más rápido hacia el fitness del mejor individuo. Al final, casi
toda la población está concentrada en el mismo valor óptimo, mientras que en
el AG Original hay individuos que terminan con valores notablemente más bajos.

Finalmente, el barrido de fuerza bruta confirma el resultado: el ángulo óptimo
coincide con lo que encontró el AG."

---

## ⏱️ SEGMENTO 7 — RESULTADOS Y COMPARACIÓN (7:15 – 8:30)

**📺 EN PANTALLA:** Mostrar el archivo `resultados_algoritmo_genetico.txt` en la sección de comparación final. Luego mostrar el INFORME compilado en la Tabla 1 de resultados (Sección 5.1).

**🎙️ LEER:**
"Estos resultados están documentados en el archivo
resultados_algoritmo_genetico.txt, que incluye el detalle generación por
generación de cada ejecución para las seis ciudades.

[Mostrar la sección de comparación en el txt, sección D)]

Comparando con la tesis: el ángulo óptimo que nuestro AG encuentra para
Trujillo es de 4.95 grados, frente a los 5.62 grados reportados por el autor.
Una diferencia de menos de 1 grado, lo que valida que la forma de la función
objetivo fue replicada correctamente.

[Pasar a mostrar el PDF del informe, Sección 5.1, Tabla 1]

En esta tabla comparativa vemos los resultados para las seis ciudades.
Lo más importante a observar es que se conserva el orden relativo exacto de
los ángulos óptimos: Iquitos tiene el menor ángulo porque está casi en el
ecuador, mientras que Tacna, la ciudad más al sur, requiere la mayor
inclinación. Esta tendencia física es perfectamente capturada por nuestra
implementación.

La energía absoluta difiere un 4 por ciento respecto a la tesis original.
Esto se debe a diferencias en los supuestos de calibración del modelo, no
declarados en el documento original. Sin embargo, el orden relativo entre
ciudades y la posición del ángulo óptimo son correctos.

La mejora memética demuestra ser superior al AG original en robustez: reduce
en más del 99 por ciento la dispersión entre el mejor y el peor individuo de
la población final."

---

## ⏱️ SEGMENTO 8 — CIERRE Y CONCLUSIONES (8:30 – 9:00)

**📺 EN PANTALLA:** Mostrar el PDF del informe en la sección de Conclusiones.

**🎙️ LEER:**
"Para concluir:

Se logró replicar íntegramente, desde cero, tanto el modelo matemático de
geometría solar como el Algoritmo Genético de la tesis, sin usar ninguna
librería externa de Inteligencia Artificial.

La mejora propuesta —el Algoritmo Memético con elitismo, mutación adaptativa
y refinamiento con la Sección Áurea— no solo mejora la velocidad de
convergencia sino que garantiza mayor robustez y consistencia de toda la
población, lo cual es especialmente relevante si se escalara el problema a
múltiples variables.

El código completo, estructurado en cuatro módulos —modelo_solar.py,
ga_original.py, ga_mejorado.py y main.py— está disponible junto con el
informe escrito.

Gracias por su atención."

---

## 📝 NOTAS ADICIONALES PARA LA GRABACIÓN

| Momento | Acción |
|--------|--------|
| Segmentos 1-2 | Tener el PDF del informe abierto en un visor (Adobe, Okular, etc.) |
| Segmentos 3-5 | Cambiar al editor de código (VS Code). Aumentar el tamaño de fuente al menos a 14pt para que se vea bien en video. |
| Segmento 6 | Abrir una terminal en la carpeta del proyecto. Si el script demora mucho, ejecutar ANTES de grabar y luego mostrar el resultado guardado en `resultados_algoritmo_genetico.txt` |
| Segmento 7 | Tener el txt abierto en el editor y el PDF del informe listo |
| Segmento 8 | Mostrar el PDF en la sección de Conclusiones |

**⚠️ Consejo:** Antes de grabar, practica leer el guión en voz alta dos veces cronometrándote. Habla despacio y con claridad, el tiempo estimado de lectura pausada da unos 9 minutos.
