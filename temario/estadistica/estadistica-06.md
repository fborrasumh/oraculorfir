# Densidades de probabilidad, estimadores y propagación

**Estadística y Tratamiento de datos** · 22 preguntas oficiales en 12 de 15 exámenes · previsión 2027: 1.4 preguntas · tendencia: estable

![Preguntas por año, 2010 a 2026](estadistica-06.svg)

Normalizar una densidad, hallar cuartiles, propagar errores y generar números aleatorios.

## Lo que pregunta el RFIR

- Una densidad debe integrar 1. Para a·x³ entre 0 y 2, a = 1/4. <sub>(1×: 2026·207)</sub>
- Los cuartiles salen de igualar la función de distribución a 0,25, 0,5 y 0,75. Para x/2 en [0,2]: 1, √2 y √3. <sub>(2×: 2018·211, 2025·186)</sub>
- Función de distribución de k/x² entre 1 y 10: F(x) = 10/9 − 10/(9x). <sub>(1×: 2023·183)</sub>
- El valor esperado es la integral de x·f(x). Si se fotografía una caída libre en instantes al azar, la distancia media es h/3. <sub>(2×: 2019·230, 2025·15)</sub>
- Si la densidad es nula en una región, la probabilidad allí es 0. <sub>(1×: 2010·226)</sub>
- La exponencial de parámetro β tiene media β y varianza β². La supervivencia es e^(−x/β). <sub>(2×: 2013·204, 2015·222)</sub>
- La ji cuadrado con n grados de libertad tiene media n y varianza 2n. <sub>(2×: 2013·219, 2014·227)</sub>
- Un estimador es no sesgado si su valor esperado coincide con el parámetro. <sub>(1×: 2012·228)</sub>
- La máxima verosimilitud exige conocer la forma de la distribución. <sub>(1×: 2014·161)</sub>
- Variables independientes tienen correlación ρ = 0. La incertidumbre de z = f(x,y) sí depende de la correlación. <sub>(2×: 2020·2, 2026·183)</sub>
- Propagación: para h = g·t²/2, el error relativo de h es el doble del de t. <sub>(2×: 2012·7, 2018·207)</sub>
- Error relativo de 1 mg en 10 cg: 1 %. <sub>(1×: 2024·199)</sub>
- Montecarlo: la varianza del estimador es inversa al número de historias. <sub>(1×: 2010·249)</sub>
- Transformación inversa: exponencial, x = −ln(1 − u)/λ; densidad 2ξ, ξ = √u. <sub>(2×: 2010·227, 2012·231)</sub>
- Regla de Hebb: si dos neuronas se activan a la vez, aumenta el peso de su conexión. <sub>(1×: 2023·197)</sub>

## Desarrollo

### Propagación general

- σ_z² = Σ(∂f/∂x_i)²·σ_i² + términos de covarianza.
- Correlación nula no implica independencia; lo contrario sí es cierto.

### Montecarlo

- El error estadístico baja como 1/√N: para reducirlo a la mitad hacen falta 4 veces más historias.

## Tarjetas de repaso

<details><summary>¿Qué condición cumple toda densidad?</summary>Integra 1.</details>

<details><summary>¿Qué media y varianza tiene la ji cuadrado?</summary>n y 2n.</details>

<details><summary>¿Cómo depende la varianza de Montecarlo del número de historias?</summary>Es inversa.</details>

<details><summary>¿Cuándo es no sesgado un estimador?</summary>Cuando su valor esperado es el parámetro.</details>

<details><summary>¿Implica ρ</summary>0 independencia? = No.</details>

<details><summary>¿Qué error relativo tiene t² respecto a t?</summary>El doble.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
