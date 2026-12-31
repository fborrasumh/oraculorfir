# Electrónica digital y lógica

**Electromagnetismo y Electrónica** · 46 preguntas oficiales en 14 de 15 exámenes · previsión 2027: 1.9 preguntas · tendencia: estable

![Preguntas por año, 2010 a 2026](electromagnetismo-19.svg)

Numeración, puertas, biestables y convertidores.

## Lo que pregunta el RFIR

- Binario: 100 es 1100100 y 9 es 01001. Un dígito hexadecimal son 4 bits; FF son 8. <sub>(5×: 2011·255, 2012·210, 2013·202, 2015·212, 2024·196)</sub>
- Complemento a dos de 8 bits: 11001000 es −56. Complemento a uno: se invierten los bits. <sub>(2×: 2010·260, 2011·252)</sub>
- 00110111 es 37 en BCD y 55 en binario. <sub>(1×: 2011·253)</sub>
- Operaciones: 100 + 10 = 110. 1110110 − 1001001 = 0101101, 55 en octal. <sub>(2×: 2014·216, 2024·197)</sub>
- XOR: 1 solo si las entradas son distintas. NOR: negación de A + B. <sub>(3×: 2012·200, 2012·214, 2026·192)</sub>
- {AND, NOT} es un conjunto universal. La yuxtaposición no es un operador lógico. <sub>(2×: 2010·255, 2010·258)</sub>
- Absorción: x·(x + y) = x. Simplificaciones: x'y + xy' + xy = x + y. <sub>(4×: 2011·254, 2015·214, 2020·165, 2022·195)</sub>
- Funciones de tres variables: se simplifican con álgebra de Boole o con mapas de Karnaugh. <sub>(5×: 2012·213, 2013·212, 2015·215, 2023·196, 2024·198)</sub>
- Para detectar 1011: A₃·A₂'·A₁·A₀. <sub>(1×: 2012·211)</sub>
- Multiplexor: 2^m entradas, m de selección y 1 salida. Codificador: 2ⁿ entradas y n salidas. Decodificador: de 4 a 16. <sub>(4×: 2010·257, 2015·206, 2015·207, 2026·208)</sub>
- Biestable: mantiene su estado. RS tras poner S = 1: Q = 1. JK con J = K = 0, no cambia; con J = K = 1, divide la frecuencia por 2. <sub>(4×: 2010·256, 2012·201, 2014·212, 2026·199)</sub>
- Convertidor de n bits: resolución 1/2ⁿ. Con 8 bits, 0,39 %. Con 4 bits y 4 V, 0,25 V. <sub>(4×: 2013·201, 2014·209, 2014·218, 2021·170)</sub>
- Ruido de digitalización: LSB²/12, proporcional al fondo de escala al cuadrado. <sub>(2×: 2012·212, 2018·231)</sub>
- ROM: datos permanentes. RAM: acceso rápido. 2048 palabras de 16 bits son 4 KB. <sub>(3×: 2013·193, 2015·196, 2025·200)</sub>
- Consumo medio de una puerta: media de los dos estados. 10 mW con 7,5 da 12,5. <sub>(1×: 2011·165)</sub>
- IPv4: 32 bits, unas 4,3·10⁹ direcciones. <sub>(1×: 2022·196)</sub>
- Procesador que hace 2 instrucciones por ciclo a 200 MHz: 400 MIPS, y la mitad en coma flotante. <sub>(1×: 2010·259)</sub>
- RESET de un circuito lógico: resistencia y condensador. <sub>(1×: 2015·202)</sub>

## Desarrollo

### De Morgan

- (A·B)' = A' + B'; (A + B)' = A'·B'.

### Puertas universales

- NAND y NOR, cada una por sí sola, permiten construir cualquier función.

## Tarjetas de repaso

<details><summary>¿Cuándo da 1 una puerta XOR?</summary>Cuando las entradas son distintas.</details>

<details><summary>¿Qué hace un JK con J</summary>K = 1? = Divide la frecuencia del reloj por 2.</details>

<details><summary>¿Qué resolución tiene un convertidor de n bits?</summary>1/2ⁿ del fondo de escala.</details>

<details><summary>¿Cuántas salidas tiene un multiplexor?</summary>Una.</details>

<details><summary>¿Qué puertas son universales por sí solas?</summary>NAND y NOR.</details>

<details><summary>¿Cuánto vale (A·B)'?</summary>A' + B'.</details>


---
_Elaborado por Claude Opus 5.6. Hechos extraídos de las respuestas oficiales del RFIR; cita = año·número de pregunta. Las novedades citan su guía._
