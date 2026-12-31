# Transistores y amplificadores

**Electromagnetismo y Electrónica** · 37 preguntas oficiales en 12 de 15 exámenes · previsión 2027: 1.3 preguntas · tendencia: baja

![Preguntas por año, 2010 a 2026](electromagnetismo-18.svg)

Zonas de trabajo del BJT, MOSFET, configuraciones y amplificador operacional.

## Lo que pregunta el RFIR

- BJT en zona activa: amplifica. Con las dos uniones en directa: saturación. <sub>(3×: 2012·198, 2015·192, 2015·213)</sub>
- β = I_C/I_B. 10 mA entre 40 μA: 250. En saturación, β es menor. <sub>(3×: 2011·245, 2018·223, 2021·42)</sub>
- I_C depende de V_BE de forma exponencial. <sub>(1×: 2014·213)</sub>
- Signos: la corriente de base tiene el mismo signo que la de colector y opuesto al de emisor. <sub>(1×: 2012·207)</sub>
- Emisor común: señal a la base, salida por el colector. <sub>(2×: 2012·205, 2015·198)</sub>
- Colector común (seguidor de emisor): ganancia de tensión cercana a 1, entrada alta y salida baja. <sub>(2×: 2012·209, 2020·161)</sub>
- Darlington: β = β₁·β₂. <sub>(1×: 2012·199)</sub>
- Resistencia dinámica de emisor: 25 mV/I_E. <sub>(1×: 2018·229)</sub>
- Divisor de tensión en la base: el punto de trabajo no depende de β. <sub>(1×: 2020·158)</sub>
- Base común, npn: ganancia = α·R_salida/R_entrada, cerca de 18 a 20. <sub>(1×: 2011·233)</sub>
- MOSFET de enriquecimiento: conduce si V_GS supera el umbral. Satura si V_DS > V_GS − V_T. <sub>(5×: 2010·221, 2011·235, 2012·197, 2013·189, 2026·180)</sub>
- JFET: unión puerta-fuente en inversa. Los de efecto campo tienen menos ruido que los bipolares. <sub>(2×: 2012·203, 2012·206)</sub>
- CMOS: un MOS de canal p y otro de canal n. Admite un amplio rango de tensiones. <sub>(2×: 2013·196, 2014·220)</sub>
- Operacional ideal: entrada infinita, salida 0. Su salida no pasa de la alimentación. <sub>(3×: 2018·233, 2020·160, 2024·180)</sub>
- No inversor: ganancia 1 + R₂/R₁, siempre mayor que 1. <sub>(1×: 2018·230)</sub>
- Producto ganancia por ancho de banda constante: 10⁵ × 5 Hz = 100 × 5 kHz. <sub>(1×: 2026·198)</sub>
- Transconductancia: corriente de salida entre tensión de entrada. <sub>(1×: 2018·227)</sub>
- La realimentación negativa de tensión baja la impedancia de salida. El oscilador usa realimentación positiva. <sub>(2×: 2012·204, 2018·228)</sub>
- −20 dB en tensión: un factor 10. 10 V pasan a 1 V. <sub>(1×: 2014·214)</sub>
- Adaptación: se multiplican los divisores de entrada y de salida. <sub>(2×: 2010·106, 2011·244)</sub>
- Triodo: ganancia = μR/(R + r_p) = 21,7. <sub>(1×: 2019·100)</sub>

## Desarrollo

### Comparación

- El BJT se controla por corriente; el MOSFET, por tensión.

### Inversor con operacional

- Ganancia −R₂/R₁.

## Tarjetas de repaso

<details><summary>¿En qué zona amplifica un BJT?</summary>En la activa.</details>

<details><summary>¿Qué ganancia tiene un seguidor de emisor?</summary>Cercana a 1.</details>

<details><summary>¿Qué impedancias tiene un operacional ideal?</summary>Entrada infinita y salida 0.</details>

<details><summary>¿Qué ganancia tiene un par Darlington?</summary>El producto de las dos.</details>

<details><summary>¿Cuándo satura un MOSFET?</summary>Si V_DS > V_GS − V_T.</details>

<details><summary>¿Qué realimentación necesita un oscilador?</summary>Positiva.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
