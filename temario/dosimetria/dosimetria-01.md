# Tiempo muerto de los detectores

**Dosimetría e Instrumentación** · 11 preguntas oficiales en 9 de 15 exámenes · previsión 2027: 0.5 preguntas · tendencia: baja

![Preguntas por año, 2010 a 2026](dosimetria-01.svg)

Modelos paralizable y no paralizable. Son problemas de una sola fórmula que caen casi todos los años.

## Lo que pregunta el RFIR

- Modelo no paralizable: n = m/(1 − m·τ), con n la tasa real y m la medida. Con 200 cuentas/s y 0,9 ms, la real es 244. <sub>(3×: 2014·195, 2019·209, 2026·173)</sub>
- La fracción de sucesos que se registra es 1 − m·τ. <sub>(3×: 2010·206, 2012·222, 2021·149)</sub>
- Al revés, m = n/(1 + n·τ). Con 10 s⁻¹ y 0,1 s se registran 5 por segundo. <sub>(1×: 2011·201)</sub>
- En el no paralizable, la tasa medida tiende a un máximo de 1/τ: con 2 μs, 500 000 cuentas/s. <sub>(1×: 2014·206)</sub>
- Es falso que el modelo no paralizable tenga un máximo en n = 1/τ y luego baje: eso ocurre en el paralizable. <sub>(2×: 2012·215, 2015·181)</sub>
- Modelo paralizable: m = n·e^(−n·τ). Se despeja τ = ln(n/m)/n. <sub>(1×: 2013·174)</sub>

## Desarrollo

### Comparación

- En el paralizable, cada suceso alarga el tiempo muerto; por eso, a tasa muy alta, casi no cuenta.
- El máximo del paralizable está en n = 1/τ y vale 1/(e·τ).

### Consejos de cálculo

- A tasas bajas ambos modelos dan lo mismo: m ≈ n·(1 − n·τ).
- Pasa todo a segundos antes de sustituir; muchos enunciados dan cuentas por minuto.

## Tarjetas de repaso

<details><summary>¿Qué fórmula da la tasa real en el no paralizable?</summary>n = m/(1 − m·τ).</details>

<details><summary>¿Qué fórmula describe el paralizable?</summary>m = n·e^(−n·τ).</details>

<details><summary>¿Cuál es la tasa máxima en el no paralizable?</summary>1/τ.</details>

<details><summary>¿Qué modelo tiene un máximo y luego baja?</summary>El paralizable.</details>

<details><summary>¿En qué coinciden los modelos?</summary>En que dan lo mismo a tasas bajas.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
