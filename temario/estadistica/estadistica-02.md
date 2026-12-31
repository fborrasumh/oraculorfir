# Distribución de Poisson

**Estadística y Tratamiento de datos** · 16 preguntas oficiales en 10 de 15 exámenes · previsión 2027: 0.7 preguntas · tendencia: baja

![Preguntas por año, 2010 a 2026](estadistica-02.svg)

Cálculo de probabilidades con una media dada. El suero con probabilidad 0,001 en 2000 personas ha salido tres veces.

## Lo que pregunta el RFIR

- P(n) = μⁿ·e^(−μ)/n!. Con media 20, P(18) = 8,4 %. <sub>(2×: 2011·239, 2015·177)</sub>
- Antes de calcular hay que pasar la media al intervalo pedido: 20 por minuto son 3,33 en 10 s. <sub>(3×: 2013·176, 2020·169, 2026·169)</sub>
- Con media 3, la probabilidad de menos de tres sucesos es del 42,3 %. <sub>(1×: 2015·157)</sub>
- Con 0,453 cuentas por segundo, P(2) = 6,5 %. Con 7 llegadas por hora, P(5) = 0,1277. <sub>(2×: 2015·175, 2025·193)</sub>
- Con 2000 personas y p = 0,001, la media es 2: P(3) = 0,180 y P(más de 2) = 0,323. <sub>(3×: 2013·210, 2014·221, 2015·221)</sub>
- En Poisson, la media y la varianza son iguales. <sub>(1×: 2012·226)</sub>
- El valor esperado de n² es a² + a. <sub>(1×: 2010·230)</sub>
- El número de cumpleaños en un día entre 1000 personas tiene media 2,74 y desviación 1,66. P(2) ≈ 0,24. <sub>(2×: 2012·232, 2019·221)</sub>
- Con 18000 cuentas en 100 horas, la media es de 3 por minuto y se aplica P(n) para el número de intervalos. <sub>(1×: 2014·200)</sub>

## Desarrollo

### Cuándo se usa

- Es el límite de la binomial con n grande, p pequeña y media n·p.
- Los sucesos deben ser independientes y tener tasa constante.

### Atajo

- P(más de k) = 1 − suma de P(0) hasta P(k).
- Para media mayor que unos 20, se aproxima a una gaussiana.

## Tarjetas de repaso

<details><summary>¿Qué relación hay entre media y varianza en Poisson?</summary>Son iguales.</details>

<details><summary>¿De qué distribución es límite Poisson?</summary>De la binomial.</details>

<details><summary>¿Cuánto vale P(0) con media μ?</summary>e^(−μ).</details>

<details><summary>¿Cuál es el valor esperado de n²?</summary>a² + a.</details>

<details><summary>¿Qué se hace primero en un problema de Poisson?</summary>Pasar la media al intervalo pedido.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
