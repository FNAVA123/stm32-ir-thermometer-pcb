# Termómetro infrarrojo STM32 — PCB de 4 capas

Termómetro portátil de **34 × 66 mm** con sensor **MLX90614**, pantalla IPS de 240 × 240 píxeles y carga por USB-C. El sensor apunta por el reverso para mantener la pantalla a la vista mientras se pulsa el botón frontal.

![R12 en 3D. Frente con pantalla y pulsador, reverso con sensor y USB-C lateral](docs/Vistas.png)

[Esquema PDF](docs/Esquema.pdf) · [Mapa de montaje](docs/Montaje.svg) · [Modelo STEP](mechanical/Ensamble_R12.step) · [Fabricación](jlcpcb/) · [Simulaciones](simulation/)

## Resumen

| Elemento | Revisión R12 |
|---|---|
| Controlador | STM32C031F6P7 en TSSOP-20. Programación por SWD en J3 |
| Sensor | MLX90614KSF-AAA-000-TU a 5 V por SMBus |
| Pantalla | Newhaven NHD-1.5-240240AF-CSXP de 1,5″ por SPI, flex de 28 contactos |
| Alimentación | LiPo 1S, cargador TP4054, regulador ME6211 de 3,3 V y elevador MT3608 |
| Conectores | USB-C lateral para alimentación y carga, JST PH de 2 pines para la batería |
| PCB | FR-4 de 1,6 mm, 4 capas, máscara azul y serigrafía blanca |
| Masa | 14 vías de unión y 18 retornos locales de las 57 vías totales |

**Estado del prototipo.** El diseño pasó las comprobaciones [ERC](reports/ERC.txt) y [DRC](reports/DRC.txt) de KiCad 10 con las reglas del proyecto. Quedan pendientes las pruebas físicas del flex, la carga y la precisión térmica. Este repositorio contiene el hardware y sus simulaciones. El firmware está pendiente.

## Abrir en KiCad

1. Descarga el repositorio completo y abre [IR_R12_4L.kicad_pro](hardware/IR_R12_4L.kicad_pro) en KiCad 10.
2. Conserva las bibliotecas y los modelos junto al proyecto. En el editor de PCB, pulsa **Alt+3** para ver el ensamble.
3. Consulta el [trazado sin rellenos](docs/Trazado.png) y las [cuatro capas de cobre](docs/Cobre.png) para seguir las señales y los retornos.

## Fabricación y montaje

Para la placa desnuda usa el [ZIP de Gerbers y taladros](jlcpcb/IR_R12_4L_Gerbers.zip). Para el montaje parcial del reverso agrega la [BOM](jlcpcb/BOM_Bottom.csv) y el [CPL](jlcpcb/CPL_Bottom.csv). Ambos cubren 48 posiciones. La [guía de montaje](jlcpcb/README.md) identifica las cinco piezas manuales y la pantalla externa.

## Carpetas

| Ruta | Contenido |
|---|---|
| [hardware/](hardware/) | Proyecto KiCad, esquema, PCB, reglas, bibliotecas y modelos locales |
| [docs/](docs/) | Esquema en PDF, vistas 3D, capas y mapa de montaje |
| [jlcpcb/](jlcpcb/) | Gerbers, taladros, materiales y posiciones |
| [mechanical/](mechanical/) | Ensamble STEP para comprobar el encaje |
| [reports/](reports/) | Revisiones eléctricas, cobre, vías y serigrafía |
| [simulation/](simulation/) | Modelos, scripts y resultados de alimentación, SMBus y retorno de masa |
