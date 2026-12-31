# Estadística de contaje: tasas e incertidumbre

**Estadística y Tratamiento de datos** · 17 preguntas oficiales en 6 de 15 exámenes · previsión 2027: 0.5 preguntas · tendencia: baja

![Preguntas por año, 2010 a 2026](estadistica-01.svg)

El problema más repetido: tasa neta, su desviación estándar y el reparto óptimo del tiempo entre muestra y fondo.

## Lo que pregunta el RFIR

- La desviación estándar de N cuentas es √N. La de la tasa es √N/t. <sub>(5×: 2011·200, 2012·151, 2014·199, 2021·125, 2021·153)</sub>
- Tasa neta: R = G/t_G − F/t_F, con σ = √(G/t_G² + F/t_F²). <sub>(4×: 2012·147, 2013·153, 2014·156, 2014·198)</sub>
- Reparto óptimo del tiempo: t_total/t_fondo = √(R_total/R_fondo). <sub>(2×: 2012·221, 2021·151)</sub>
- El tiempo mínimo para una incertidumbre relativa dada se despeja de la varianza de la tasa neta. <sub>(3×: 2012·220, 2014·201, 2015·180)</sub>
- Cociente de dos medidas: los errores relativos se suman en cuadratura. Con 16265 y 8192 cuentas: 1,985 ± 0,027. <sub>(2×: 2013·181, 2014·208)</sub>
- Si una constante de desintegración es pequeña frente al tiempo de medida, σ = √(λ·N) ≈ √A en 1 s. Con 37 Bq son 6,08 s⁻¹. <sub>(1×: 2015·176)</sub>

## Desarrollo

### Ejemplos de control

- 900 cuentas en 5 s son 180 ± 6 cuentas por segundo.
- 100 cuentas en 10 s son 10 ± 1 s⁻¹.

### Trampas

- Nunca se hace la raíz de una tasa: la raíz se aplica a las cuentas y después se divide por el tiempo.
- En una resta de tasas, las varianzas se suman, no se restan.

## Tarjetas de repaso

<details><summary>¿Cuál es la desviación estándar de N cuentas?</summary>√N.</details>

<details><summary>¿Cómo se reparte el tiempo entre total y fondo?</summary>Como la raíz del cociente de sus tasas.</details>

<details><summary>¿Se restan las varianzas al restar el fondo?</summary>No, se suman.</details>

<details><summary>¿Qué tasa dan 900 cuentas en 5 s?</summary>180 ± 6 por segundo.</details>

<details><summary>¿Cómo se combinan los errores de un cociente?</summary>Se suman en cuadratura los relativos.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
