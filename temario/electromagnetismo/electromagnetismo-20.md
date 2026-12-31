# Señales, ruido y comunicaciones

**Electromagnetismo y Electrónica** · 21 preguntas oficiales en 10 de 15 exámenes · previsión 2027: 0.6 preguntas · tendencia: baja

![Preguntas por año, 2010 a 2026](electromagnetismo-20.svg)

Ruido, filtros, modulación, muestreo y capacidad de un canal.

## Lo que pregunta el RFIR

- Shannon: C = B·log₂(1 + S/N). Si S/N = 1, C = B. <sub>(3×: 2010·252, 2013·197, 2015·204)</sub>
- Nyquist: la frecuencia de muestreo debe ser al menos el doble de la máxima. Para 1 kHz, 2 kHz. <sub>(1×: 2018·235)</sub>
- Ruido térmico (Johnson): potencia kTB, lineal con T. Con mitad de T y doble de banda, igual. <sub>(2×: 2014·197, 2023·178)</sub>
- Ruido 1/f: proporcional al logaritmo del cociente de frecuencias. <sub>(1×: 2014·210)</sub>
- Ruido de un fotodetector: ∝ √(área·ancho de banda). <sub>(1×: 2013·190)</sub>
- Amplificadores en cascada: manda el ruido del primero. La figura de ruido se da en dB. <sub>(2×: 2012·208, 2015·201)</sub>
- AM: el ancho de banda es el doble que el del mensaje. Banda comercial, según la respuesta oficial, de 10 kHz a 1 MHz. <sub>(2×: 2010·250, 2010·254)</sub>
- Potencia media de una señal AM: (V_c²/2R)·(1 + V_m²/(2V_c²)). <sub>(1×: 2010·114)</sub>
- Un modulador es un circuito no lineal. <sub>(1×: 2015·197)</sub>
- Q = f₀/Δf. Cavidad de 3 GHz con Q = 2000: 1,5 MHz. <sub>(2×: 2015·163, 2019·234)</sub>
- Un polo dominante es el de frecuencia mucho menor que las demás. Un solo polo cae 20 dB por década. <sub>(2×: 2014·215, 2015·209)</sub>
- Butterworth: respuesta lo más plana posible. <sub>(1×: 2022·200)</sub>
- Conformador semigaussiano: un CR seguido de varios RC. <sub>(1×: 2020·159)</sub>
- 0,2 V de pico a pico son 0,1 V de amplitud. <sub>(1×: 2015·210)</sub>

## Desarrollo

### Decibelios

- Potencia: 10·log₁₀(P₂/P₁). Tensión: 20·log₁₀(V₂/V₁).

### Muestreo

- Si se muestrea por debajo de Nyquist aparecen frecuencias falsas (solapamiento).

## Tarjetas de repaso

<details><summary>¿Cuál es la fórmula de Shannon?</summary>C = B·log₂(1 + S/N).</details>

<details><summary>¿Con qué frecuencia mínima se muestrea?</summary>El doble de la máxima de la señal.</details>

<details><summary>¿Cómo depende el ruido térmico de T?</summary>Linealmente en potencia.</details>

<details><summary>¿Qué filtro es más plano?</summary>El Butterworth.</details>

<details><summary>¿Qué ancho de banda tiene una señal AM?</summary>El doble que el mensaje.</details>

<details><summary>¿Qué amplificador fija el ruido de una cadena?</summary>El primero.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
