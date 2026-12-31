# Binomial y combinatoria aplicada

**Estadística y Tratamiento de datos** · 12 preguntas oficiales en 9 de 15 exámenes · previsión 2027: 0.4 preguntas · tendencia: baja

![Preguntas por año, 2010 a 2026](estadistica-03.svg)

Monedas, dados, ventas y permutaciones con repetición.

## Lo que pregunta el RFIR

- Binomial: P(k) = C(n,k)·p^k·(1 − p)^(n − k). <sub>(4×: 2012·229, 2014·224, 2015·217, 2018·209)</sub>
- Cuatro monedas: 1/16, 1/4, 3/8, 1/4 y 1/16 para 0 a 4 caras. <sub>(1×: 2012·248)</sub>
- Nueve o más caras en 10 intentos: 11/1024 = 0,0107. <sub>(1×: 2011·258)</sub>
- Un 3 como mucho una vez en cinco tiradas de dado: 3125/3888. <sub>(1×: 2019·222)</sub>
- Paseo aleatorio: tras n pasos solo se alcanzan posiciones con la misma paridad que n. <sub>(1×: 2013·221)</sub>
- Permutaciones con repetición: n!/(a!·b!·…). Con a, a, a, b, b, c, c, d salen 1680. <sub>(2×: 2014·225, 2015·220)</sub>
- Repartir seis chicas y seis chicos en dos grupos iguales y equilibrados: C(6,3)²/C(12,6) ≈ 0,4. <sub>(1×: 2022·179)</sub>
- Si cada átomo sobrevive con probabilidad e^(−λt), los 15 lo hacen con esa probabilidad elevada a 15. <sub>(1×: 2021·128)</sub>

## Desarrollo

### Momentos

- Media de la binomial: n·p. Varianza: n·p·(1 − p).
- La probabilidad de «al menos uno» es 1 − (1 − p)ⁿ.

### Contar

- Si importa el orden, se usan permutaciones o variaciones; si no importa, combinaciones.
- Extraer sin reposición cambia la probabilidad en cada paso.

## Tarjetas de repaso

<details><summary>¿Cuál es la media de una binomial?</summary>n·p.</details>

<details><summary>¿Cuál es su varianza?</summary>n·p·(1 − p).</details>

<details><summary>¿Cómo se cuentan ordenaciones con letras repetidas?</summary>n! entre los factoriales de las repeticiones.</details>

<details><summary>¿Qué probabilidad hay de al menos un éxito?</summary>1 − (1 − p)ⁿ.</details>

<details><summary>¿Cuál es la probabilidad de 2 caras con 4 monedas?</summary>3/8.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
