# Simulaciones eléctricas · IR R12

La placa tiene 57 vías. Las 14 marcadas en amarillo unen los rellenos exteriores de masa con In2. Se mantuvo libre de vías adicionales el cuello del sensor. El dibujo de pistas omite los rellenos para facilitar la lectura.

![Uniones y resultados](../docs/Simulaciones.png)

## Retorno de masa

Se comparó la R12 con una copia de la misma geometría sin las 14 vías adicionales, con los planos recalculados en KiCad. Las inyecciones son independientes entre dos pads. Son pruebas de resistencia en corriente continua, sin inductancia, radiación ni acoplamiento entre pistas.

| Trayecto | Corriente de prueba | Sin uniones nuevas | R12 | Reducción |
|---|---:|---:|---:|---:|
| U2.2 a J1.A1 | 259 mA | 2,162 mΩ | 1,992 mΩ | 7,9 % |
| U1.5 a J2.2 | 30 mA | 3,277 mΩ | 3,158 mΩ | 3,7 % |
| J4.4 a J2.2 | 100 mA | 10,017 mΩ | 9,877 mΩ | 1,4 % |
| U4.2 a C7.2 | 100 mA | 1,326 mΩ | 1,319 mΩ | 0,5 % |
| U5.4 a U1.5 | 2 mA | 2,160 mΩ | 2,147 mΩ | 0,6 % |
| U3.2 a J2.2 | 135 mA | 3,422 mΩ | 3,272 mΩ | 4,4 % |

La caída de retorno entre U2 y un único pad de USB bajó de 0,560 a 0,516 mV. El puerto real tiene más contactos de masa en paralelo. La mejora absoluta es pequeña y los cambios inferiores al 1 % son poco concluyentes.

Se resolvió una red de resistencias con cobre exterior de 35 µm, In2 de 15,2 µm y resistividad de 1,724 × 10⁻⁸ Ω·m. La malla de 0,125 mm usa 319 064 nodos. La malla de 0,20 mm dio 7,8 % de mejora en el trayecto USB. Se aproximaron pads como rectángulos sólidos y barriles como enlaces puntuales con metalización de 20 µm. Los huecos de los taladros de masa se simplificaron. Ver [datos y sensibilidad de malla](masa.csv).

## Alimentación y batería

Se ejecutaron 30 transitorios de 6 ms con ngspice. Se aplicó un pulso de 3 ms desde 30 mA hasta 100, 135 o 200 mA, con flancos de 2 µs. A 135 mA se obtuvieron los siguientes mínimos.

| Entrada en vacío | V_SYS | Riel de 3,3 V |
|---|---:|---:|
| USB 5,00 V | 4,552 V | 3,293 V |
| Batería 3,70 V | 3,653 V | 3,293 V |
| Batería 3,50 V | 3,453 V | 3,293 V |
| Batería 3,40 V | 3,352 V | 3,217 V |
| Batería 3,20 V | 3,152 V | 3,017 V |

Con USB de 4,75 V y carga de 200 mA, el modelo alcanza 474 mA de entrada, cerca de los 500 mA nominales de F1. Con 5,25 V y una celda a 3,2 V se estiman 0,51 W en U2. Medir la corriente, el calentamiento y la desviación del sensor durante la carga. Ensayar el brillo máximo y establecer el umbral de batería baja con la pantalla real.

El modelo usa capacitancias ideales de 20 µF en V_SYS y 15 µF en salida. El [ME6211](https://datasheet.lcsc.com/datasheet/pdf/d15331d096a848ac81a26b001a32d4e3.pdf) se aproxima mediante 1 Ω en caída, basado en 100 mV a 100 mA, 50 mΩ en regulación y límite de 500 mA. Se supone 0,25 Ω de fuente USB y fusible, 25 mΩ de entrada, 105 mΩ de distribución y 0,32 V de diodo. En batería se suponen 150 mΩ de celda y 160 mΩ de interruptor y recorrido. Son valores agrupados para explorar escenarios. La carga se fija en 259 mA y el elevador se representa mediante 50 mW de salida y eficiencia del 80 %. No se simularon el arranque, rizado del MT3608, lazo de control, fugas, protección térmica ni conmutación entre fuentes. [Resultados completos](alimentacion.csv).

## Bus de medida

Se simuló una línea de drenador abierto con 3,3 kΩ a 4,964 V y 50 Ω al conducir. El tiempo del 30 al 70 % fue de 280 ns a 100 pF y 1,118 µs a 400 pF. La capacitancia es una variable de prueba. El [MLX90614 Axx](https://www.melexis.com/-/media/files/documents/datasheets/mlx90614-datasheet-melexis.pdf) especifica 4,5 a 5,5 V y 10 a 100 kHz. Medir el bus y comprobar tolerancia, modo de los pines y secuencia de encendido del [STM32C031](https://www.st.com/resource/en/datasheet/stm32c031f6.pdf) antes de conectar las subidas a 5 V. [Barrido RC](bus.csv).

## Reproducción

Desde la carpeta simulation ejecutar `python3 masa.py` con NumPy, SciPy y Shapely 2. Los archivos gnd0.json y gnd12.json contienen la geometría de control y la final. Ejecutar `python3 pruebas.py` con ngspice instalado para regenerar los 36 circuitos, registros y tablas de alimentación y bus. Estas estimaciones requieren validación física. No se realizó simulación térmica ni de compatibilidad electromagnética.
