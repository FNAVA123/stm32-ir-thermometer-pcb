# Fabricación y montaje · R12

| Pedido | Archivos |
|---|---|
| PCB de cuatro capas | [Gerbers y taladros](IR_R12_4L_Gerbers.zip) |
| Montaje parcial en B.Cu | [BOM de compra](BOM_Bottom.csv) y [CPL de colocación](CPL_Bottom.csv) |
| Compra y revisión manual | [Lista completa](BOM_Completa.csv) y [mapa de montaje](../docs/Montaje.svg) |

El diseño usa FR-4 de 1,6 mm, cobre exterior de 35 µm, máscara azul, serigrafía blanca y acabado ENIG. Confirmar el apilado del fabricante. Comprobar las cuatro capas, la ranura del flex y los taladros metalizados y sin metalizar en la vista previa.

## Montaje

Las 48 posiciones automáticas corresponden a 23 referencias de compra. Revisar polaridad, origen y rotación en la vista del ensamblador, especialmente J1, J2, J4, diodos y circuitos integrados.

- **Reverso**. Completar U1 (STM32C031F6P7), L1 (Sunlord SWPA4020S220MT de 22 µH) y U5 (MLX90614). Soldar los cuatro terminales de U5 desde el frente.
- **Frente**. Montar D3 y SW1. Instalar la pantalla después de soldar.
- **Programación**. J3 son cinco orificios para pines de prueba. Desde el pad cuadrado siguen 3V3, CLK, GND, DIO y RST. El pin 1 de J2 es positivo.

![Reverso con USB-C lateral y conector de batería](../docs/USB.png)

## Verificaciones del primer prototipo

1. Comprobar la entrada del cable USB-C por el canto izquierdo visto desde el reverso, el tornillo H4 y el apoyo del pulsador. J1 aparece a 270° en el CPL.
2. Verificar el contacto inferior del FH12 y el pliegue del flex por la ranura de 23,2 × 2,4 mm. La [ficha de la pantalla](https://newhavendisplay.com/content/specs/NHD-1.5-240240AF-CSXP.pdf) recomienda otro conector. Confirmar paso, espesor, orientación del pin 1 y radio de curvatura antes de pedir un lote.
3. Comprobar en banco el riel de 3,3 V con batería baja, la retroiluminación y los 5 V del sensor. El [modelo de alimentación](../simulation/) estima 3,22 V con batería de 3,4 V y carga de 135 mA.
4. Medir consumo, calentamiento y desviación del sensor durante la carga. Validar la corriente programada frente a las especificaciones de la celda utilizada.

El [ensamble STEP](../mechanical/Ensamble_R12.step) incluye modelos aproximados de J1, J2, SW1, U5 y pantalla con flex. El modelo de pantalla se vincula a D3 para mantener su posición. Consultar los [créditos de los modelos](../hardware/modelos/Origen.md).
