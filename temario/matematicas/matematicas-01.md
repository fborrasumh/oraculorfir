# Transformadas de Fourier y de Laplace

**Matemáticas y Métodos numéricos** · 12 preguntas oficiales en 7 de 15 exámenes · previsión 2027: 0.7 preguntas · tendencia: sube

![Preguntas por año, 2010 a 2026](matematicas-01.svg)

Pares de transformadas que hay que saber de memoria y propiedades de la convolución.

## Lo que pregunta el RFIR

- Laplace de e^(at): 1/(s − a). De t^(n−1)·e^(at)/Γ(n): 1/(s − a)ⁿ. <sub>(2×: 2013·208, 2018·198)</sub>
- Laplace de sen(at)/a: 1/(s² + a²). De cosh(t): s/(s² − 1). <sub>(2×: 2023·191, 2026·191)</sub>
- El producto de dos transformadas de Laplace corresponde a la convolución de las funciones. <sub>(1×: 2013·217)</sub>
- Convolución: h(α) = ∫f(β)·g(α − β)dβ. <sub>(1×: 2013·225)</sub>
- Fourier de c·e^(−a|x|): 2·c·a/(ω² + a²), una lorentziana. <sub>(1×: 2018·199)</sub>
- La transformada de Fourier de una constante es proporcional a δ(ω). <sub>(1×: 2022·181)</sub>
- Escalado: F{f(ax)}(ω) = F(ω/a)/|a|. Olvidar el valor absoluto es el error habitual. <sub>(1×: 2019·227)</sub>
- La serie de Fourier de una función continua a trozos, con derivada también a trozos, converge en todos los puntos. <sub>(1×: 2022·185)</sub>
- En una serie de Fourier, la potencia media es la suma de los cuadrados de las amplitudes entre 2 (Parseval). <sub>(1×: 2022·184)</sub>
- La función Beta de Euler dio origen a la teoría de cuerdas. <sub>(1×: 2010·245)</sub>

## Desarrollo

### Pares básicos

- Laplace: 1 ↔ 1/s; t ↔ 1/s²; cos(at) ↔ s/(s² + a²).
- La transformada de Fourier de una gaussiana es otra gaussiana, de anchura inversa.

### Discontinuidades

- En un salto, la serie de Fourier converge al valor medio de los dos límites laterales.
- Una función par solo tiene cosenos y una impar, solo senos.

## Tarjetas de repaso

<details><summary>¿Cuál es la transformada de Laplace de e^(at)?</summary>1/(s − a).</details>

<details><summary>¿Cuál es la transformada de Fourier de una constante?</summary>Una delta de Dirac.</details>

<details><summary>¿Qué operación corresponde al producto de transformadas?</summary>La convolución.</details>

<details><summary>¿A qué converge la serie de Fourier en un salto?</summary>A la media de los límites laterales.</details>

<details><summary>¿Cuál es la transformada de Laplace de t?</summary>1/s².</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
