# -*- coding: utf-8 -*-
"""Lote 16: retencion - calculos y casos (35 ejemplos)."""
from common import ex, uvt, pct, money, conv, ret_dividendos

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("Pagué tres facturas: honorarios, servicios y un premio. ¿Cuánto retengo en cada una?",
"""Depende del concepto, y las tres tarifas son distintas.

Suponiendo beneficiarios **no obligados a declarar** y facturas de $10.000.000 cada una:

**1. Honorarios (art. 392):** tarifa del **10%**.
`$10.000.000 × 10% = $1.000.000`

**2. Servicios (art. 392):** tarifa del **6%**.
`$10.000.000 × 6% = $600.000`

**3. Premio (arts. 402 y 415):** ganancia ocasional al **10%**, si supera 48 UVT.
`$10.000.000 × 10% = $1.000.000`

**Total retenido: $2.600.000**

**Fíjese en que honorarios y premio coinciden en tarifa pero no en naturaleza:** uno es renta ordinaria y el otro ganancia ocasional. Se declaran en renglones distintos.

**Ojo con el umbral del premio.** En 2026, 48 UVT equivalen a """ + conv(48) + """. Los $10.000.000 lo superan con creces.

**Y con los servicios:** si el beneficiario **sí** está obligado a declarar, la tarifa del 6% no aplica: rige la que señale el Gobierno.""",
"ET-392", 2026, art="ET arts. 392, 402 y 415",
computos=[10000000, pct(10000000, 10), pct(10000000, 6), 2600000, uvt(48, 2026)])

add("Una sola factura incluye mercancía y servicio de instalación. ¿Retengo por los dos?",
"""**Sí, por ambos**, si los dos conceptos están sujetos a retención, pero con tarifas distintas.

**La mercancía:** la compra de bienes muebles no tiene retención por el art. 392 (ese artículo cubre honorarios, comisiones, servicios y arrendamientos). Si el vendedor es persona natural, puede aplicar la retención de **activos fijos** del art. 398 solo si es un activo fijo suyo, no inventario.

**El servicio de instalación:** sí está sujeto, al **6%** si el prestador no está obligado a declarar (art. 392).

**Ejemplo.** Factura de $50.000.000: $45.000.000 de mercancía y $5.000.000 de instalación.

1. Mercancía: sin retención por renta (es inventario del proveedor)
2. Instalación: $5.000.000 × 6% = **$300.000**
3. Retención total: **$300.000**

**Ojo con el IVA, que sí se calcula distinto.** El art. 447 incluye las **instalaciones** en la base gravable, así que el IVA se liquida sobre los $50.000.000 completos, no solo sobre la mercancía.

**Y ojo con la base de retención:** se retiene sobre el valor del servicio, no sobre el total de la factura.""",
"ET-392", 2026, art="ET arts. 392, 398 y 447",
computos=[50000000, 45000000, 5000000, pct(5000000, 6)])

add("Pagué honorarios de $20.000.000 a un profesional que aporta $1.600.000 a salud y pensión. ¿Sobre qué retengo?",
"""Sobre **$18.400.000**, no sobre el total.

El art. 392 del ET fija la retención sobre el "valor del correspondiente pago o abono en cuenta". Y el art. 388 permite detraer de la base los conceptos que enumera.

**En honorarios, el aporte obligatorio a salud y pensión** se descuenta de la base, en la medida en que cumpla los requisitos.

**Cálculo.**

1. Honorarios: $20.000.000
2. Aportes obligatorios: −$1.600.000
3. Base: **$18.400.000**
4. Retención al 10% (no obligado a declarar): $18.400.000 × 10% = **$1.840.000**

**Compare con retener sobre el total:** $20.000.000 × 10% = $2.000.000. La diferencia es **$160.000** a favor del profesional.

**Ojo con el orden del art. 388:** primero se restan los ingresos no constitutivos, después las deducciones y rentas exentas, y luego se aplica el tope del 40%.

**Y con la condición del beneficiario:** si estuviera obligado a declarar, la tarifa del 10% no aplicaría.""",
"ET-392", 2026, art="ET arts. 388 y 392",
computos=[20000000, 1600000, 18400000, pct(18400000, 10), pct(20000000, 10), 160000])

add("Contrato de prestación de servicios por $36.000.000 a 12 meses, con pagos trimestrales. ¿Cómo retengo?",
"""Con **pagos mensualizados**, y reteniendo la suma total cuando pague.

El parágrafo 2 del art. 383 del ET: la retención de ese artículo aplica a las rentas de trabajo que **no provengan de relación laboral**, y se hace por "pagos mensualizados":

1. se toma el **monto total del contrato**;
2. se restan los **aportes obligatorios a salud y pensiones**;
3. se **divide por el número de meses** de vigencia;
4. ese valor mensual es la **base** que se ubica en la tabla.

**Y si los pagos no son mensuales:** el pagador debe hacer el cálculo igual y, **cuando realice el pago, retener el equivalente a la suma total de la retención mensualizada**.

**Ejemplo.**

1. Contrato: $36.000.000 a 12 meses
2. Base mensual: $36.000.000 ÷ 12 = **$3.000.000**
3. Esa base se ubica en la tabla del art. 383 y de allí sale el porcentaje
4. Si paga cada trimestre, retiene **3 veces** la retención mensual

**Ojo:** no se puede fraccionar el contrato en varios para reducir la base mensual. La norma toma el **monto total** y lo divide por la **vigencia**.

**Y la tabla del art. 383 es una imagen** en la fuente: aquí se explica el procedimiento, no los rangos.""",
"ET-383", 2026, art="ET arts. 383 y 386", computos=[36000000, 3000000])

add("Pagué $30.000.000 de regalías y $20.000.000 de servicios técnicos a la misma empresa extranjera. ¿Cuánto retengo?",
"""**$10.000.000** en total, porque ambos conceptos van al 20%.

El art. 408 del ET:
- incluye las **regalías** entre los conceptos al **20%** del valor nominal;
- y en su inciso 2 fija la **tarifa única del 20%** para **consultorías, servicios técnicos y asistencia técnica** de no residentes.

**Cálculo.**

1. Regalías: $30.000.000 × 20% = **$6.000.000**
2. Servicios técnicos: $20.000.000 × 20% = **$4.000.000**
3. Total retenido: **$10.000.000**

**Fíjese en que no hay diferencia de tarifa**, aunque los conceptos sean distintos. Eso simplifica el cálculo pero no la declaración: cada concepto va en su renglón.

**Ojo con un tercer concepto que sí cambia:** si parte del pago fuera por **administración o dirección** del art. 124, la tarifa sería del **33%**.

**Y con el transporte internacional:** si hubiera un componente de flete, aplicaría el **5%** del art. 414-1, no el 20%.""",
"ET-408", 2026, art="ET arts. 124, 408 y 414-1",
computos=[30000000, 20000000, pct(30000000, 20), pct(20000000, 20), 10000000])

add("En una misma factura me retuvieron renta e IVA. ¿Es correcto?",
"""**Sí.** Son dos retenciones distintas sobre la misma operación, y ambas pueden coexistir.

**Renta (art. 392):** sobre el valor del servicio, según el concepto.
**IVA (art. 437-1):** sobre el **impuesto**, no sobre la base.

**Ejemplo.** Servicio de $10.000.000 a un prestador no obligado a declarar, con IVA del 19%:

1. IVA: $10.000.000 × 19% = **$1.900.000**
2. Retención de renta (6%): $10.000.000 × 6% = **$600.000**
3. Retención de IVA (15% del impuesto, art. 437-1): $1.900.000 × 15% = **$285.000**
4. Total factura: $11.900.000
5. Neto a girar: $11.900.000 − $600.000 − $285.000 = **$11.015.000**

**Fíjese en las bases:** la renta se retiene sobre el **valor del servicio**; el IVA, sobre el **impuesto**.

**Ojo:** la retención de IVA puede llegar al **100% del impuesto** en los casos de los parágrafos 1 y 2 del art. 437-1 (servicios de los numerales 3 y 8 del art. 437-2, y bienes de los arts. 437-4 y 437-5).

**Y se declaran en formularios distintos.**""",
"ET-392", 2026, art="ET arts. 392, 437-1 y 437-2",
computos=[10000000, pct(10000000, 19), pct(10000000, 6), pct(1900000, 15),
          11900000, 11015000])

add("Le pagué a una IPS $80.000.000 por un servicio integral de salud. ¿Qué retención aplica?",
"""El **2%**.

El art. 392 del ET: los **servicios integrales de salud** que involucran servicios calificados y no calificados, prestados a un usuario por **Instituciones Prestadoras de Salud (IPS)**, que comprenden **hospitalización, radiología, medicamentos, exámenes y análisis de laboratorio clínico**, están sometidos a la tarifa del **dos por ciento (2%)**.

**Cálculo.**

1. Base: $80.000.000
2. Tarifa 2%
3. Retención: **$1.600.000**

**Cuatro condiciones para que aplique:**
1. que sea un servicio **integral** de salud;
2. prestado por una **IPS**;
3. que comprenda los componentes que el artículo enumera (hospitalización, radiología, medicamentos, exámenes, laboratorio);
4. que involucre servicios **calificados y no calificados**.

**Ojo:** no es el 2% para cualquier pago a una IPS. Un servicio aislado, que no sea integral, va a la tarifa general de servicios.

**Y con el IVA:** los servicios médicos y hospitalarios para la salud humana están **excluidos** (art. 476, numeral 1), así que no hay IVA ni retención de IVA sobre ellos.""",
"ET-392", 2026, art="ET arts. 392 y 476",
computos=[80000000, pct(80000000, 2)])

add("Le pagué a un diseñador gráfico $12.000.000. ¿Tiene tarifa especial?",
"""**Sí: 4%**, si la actividad está en la lista del art. 392.

El art. 392 del ET fija en el **cuatro por ciento (4%)** la retención por honorarios, comisiones y prestación de servicios de las **27 actividades de inclusión total de la Cuenta Satélite de Cultura y Economía Naranja** del DANE.

Entre ellas: **actividades especializadas de diseño (CIIU 7410)**, publicidad (7310), fotografía (7420), edición de libros (5811), creación musical (9002).

**Cálculo.**

1. Base: $12.000.000
2. Tarifa 4%
3. Retención: **$480.000**

**Compare con la tarifa general:** si el diseñador no estuviera en la lista, como no obligado a declarar pagaría el **10%** en honorarios o el **6%** en servicios. El 4% es un alivio de 6 o 2 puntos.

**Ojo:** la tarifa depende de que la actividad esté **en la lista con su código CIIU**. "Ser creativo" no basta.

**Y la lista es de 27 actividades:** si la suya no aparece, no aplica el 4%.""",
"ET-392", 2026, computos=[12000000, pct(12000000, 4), pct(12000000, 10), pct(12000000, 6)])

add("Contrato de vigilancia por $300.000.000. ¿Cuánto retengo de renta y cuánto de IVA?",
"""Depende de si la entidad cumple las condiciones del art. 468-3, numeral 4.

**Renta:** la retención es por el concepto de **servicios** (art. 392), sobre el **valor del pago**, a la tarifa vigente. Suponiendo 6% (no obligado a declarar): $300.000.000 × 6% = **$18.000.000**.

**IVA:** si la entidad cumple las condiciones del numeral 4 del art. 468-3 (personas con discapacidad certificada, objeto social exclusivo, vigilada por la Superintendencia de Economía Solidaria), el servicio va al **5%** y la base es el **AIU**, que no puede ser inferior al **10% del contrato** (art. 462-1).

1. AIU mínimo: 10% de $300.000.000 = **$30.000.000**
2. IVA al 5%: $30.000.000 × 0,05 = **$1.500.000**

**Si NO cumple esas condiciones:** el servicio va al **19%** general del art. 468, sobre el valor del servicio.

**Y la retención de IVA** (art. 437-1) se aplica sobre esos $1.500.000, por defecto al 15%: **$225.000**.

**Ojo con la diferencia de bases:** renta se retiene sobre el **pago**; IVA se liquida sobre el **AIU**. Son bases distintas en la misma factura.""",
"ET-392", 2026, art="ET arts. 392, 462-1, 468 y 468-3",
computos=[300000000, pct(300000000, 6), pct(300000000, 10),
          pct(30000000, 5), pct(1500000, 15)])

add("Vendí chatarra por $40.000.000 a una siderúrgica. ¿Qué me retienen?",
"""Dos retenciones: **IVA al 100%** y, si corresponde, **renta al 1%**.

**IVA (art. 437-4):** el IVA causado en la venta de chatarra de las partidas 72.04, 74.04 y 76.02 se genera cuando se vende a las **siderúrgicas**, y **es retenido en el 100% por la siderúrgica**.

1. IVA al 19% (art. 468, 2026): $40.000.000 × 0,19 = **$7.600.000**
2. Retención de IVA: **$7.600.000** (el 100%)

**Renta (art. 398):** si usted es **persona natural** y la chatarra es un activo fijo suyo, aplica el **1%** del valor de la enajenación.

1. Retención de renta: $40.000.000 × 1% = **$400.000**

**Total retenido: $8.000.000.** Usted recibe $40.000.000 (sin IVA) y soporta $400.000 de retención de renta.

**Ojo con la calificación de siderúrgica.** El parágrafo 1 del art. 437-4 la define por la actividad económica principal registrada. Una comercializadora que no sea siderúrgica no aplica la retención del 100%.

**Y no confunda las dos retenciones:** se declaran en formularios distintos y tienen bases distintas.""",
"ET-437-4", 2026, art="ET arts. 398, 437-4 y 468",
computos=[40000000, pct(40000000, 19), pct(40000000, 1), 8000000])

add("Vendí tabaco en rama por $25.000.000 a una tabacalera. ¿Cuánto me retienen?",
"""El **100% del IVA**, más la retención de renta si aplica.

**IVA (art. 437-5):** el IVA causado en la venta de **tabaco en rama o sin elaborar y desperdicios de tabaco** de la partida **24.01** se genera cuando se venden a la **industria tabacalera** por parte de productores, y **es retenido en el 100% por la empresa tabacalera**.

1. IVA al 19%: $25.000.000 × 0,19 = **$4.750.000**
2. Retención de IVA: **$4.750.000**

**Renta:** si usted es persona natural y el tabaco es activo fijo, aplica el **1%** del art. 398: **$250.000**. Si es inventario de su actividad, no aplica esa retención.

**Dos condiciones del art. 437-5:**
1. que el bien sea de la partida **24.01**;
2. que el comprador sea **industria tabacalera** y el vendedor **productor**.

**Ojo:** una venta a un intermediario que no sea tabacalera no activa la retención del 100%.

**Y el art. 437-1, parágrafo 2** confirma la regla: en los bienes de los arts. 437-4 y 437-5 la retención equivale al **100% del impuesto**.""",
"ET-437-5", 2026, art="ET arts. 398, 437-1, 437-5 y 468",
computos=[25000000, pct(25000000, 19), pct(25000000, 1)])

add("Le vendí un avión a la Aerocivil por $900.000.000. ¿Cuánto me retienen?",
"""El **100% del IVA**, o sea $171.000.000.

**IVA:** el numeral 6 del art. 437-2 del ET designa a la **Unidad Administrativa de Aeronáutica Civil** como agente retenedor **por el 100% del IVA** que se cause en la venta de aerodinos.

1. IVA al 19% (art. 468, 2026): $900.000.000 × 0,19 = **$171.000.000**
2. Retención: **$171.000.000** (100%)
3. Neto que recibe: **$900.000.000**

**Y hay un trámite adicional:** el art. 420-1 exige que, en ventas de aerodinos que sean **activos fijos**, el pago del IVA **se acredite ante la Aerocivil en el momento del registro** de la operación.

**Renta:** si usted es persona natural y el avión es activo fijo, aplica el **1%** del art. 398: **$9.000.000**.

**Ojo con la responsabilidad:** en aerodinos, el **vendedor ocasional** también es responsable de IVA (art. 437, literal b), y el parágrafo 1 del art. 420 los exceptúa de la regla que excluye los activos fijos. Por eso una venta aislada de avión lleva IVA.""",
"ET-437-2", 2026, art="ET arts. 398, 420, 420-1, 437 y 437-2",
computos=[900000000, pct(900000000, 19), pct(900000000, 1)])

add("Me pagaron con tarjeta de crédito $5.000.000 por un servicio. ¿Quién retiene y cuánto?",
"""Retiene la **emisora de la tarjeta** o la **entidad adquirente**, y el monto depende del IVA.

**IVA:** si el servicio está gravado, $5.000.000 × 19% = **$950.000**.

**Retención de IVA (art. 437-1):** por defecto, **15% del impuesto**: $950.000 × 15% = **$142.500**.

**Quién la practica.** El numeral 5 del art. 437-2: las **entidades emisoras de tarjetas de crédito y débito y sus asociaciones**, en el momento del pago a los establecimientos afiliados. Y si el pago se hace por intermedio de **entidades adquirentes o pagadoras**, la retención la practica **dichas entidades**.

**Un detalle del mismo numeral:** el valor del impuesto **no hace parte de la base para determinar las comisiones** de la tarjeta. Es decir, la comisión se calcula sobre $5.000.000, no sobre $5.950.000.

**Y la retención de renta** va aparte: si el servicio es de una persona natural no obligada a declarar, el 6% del art. 392 = **$300.000**.

**Ojo:** el art. 401-4 exceptúa de retención de renta los pagos a personas naturales **no responsables de IVA** por actividades ordinarias a través de billeteras y pasarelas. No aplica si usted es responsable de IVA.""",
"ET-437-2", 2026, art="ET arts. 392, 401-4, 437-1 y 437-2",
computos=[5000000, pct(5000000, 19), pct(950000, 15), pct(5000000, 6)])

add("Soy gran contribuyente y compré $20.000.000 en mercancía. ¿Retengo IVA?",
"""**Sí.** El numeral 2 del art. 437-2 del ET designa como agentes de retención de IVA a quienes estén catalogados como **grandes contribuyentes** por la DIAN, **sean o no responsables del IVA**.

**Cálculo.** Mercancía de $20.000.000 con IVA del 19%:

1. IVA facturado: $20.000.000 × 0,19 = **$3.800.000**
2. Retención por defecto (15%, art. 437-1): $3.800.000 × 0,15 = **$570.000**
3. Pago al proveedor: $23.800.000 − $570.000 = **$23.230.000**

**Fíjese en el "sean o no responsables".** Un gran contribuyente que no sea responsable de IVA igualmente retiene cuando adquiere bienes o servicios gravados.

**Ojo con la tarifa.** El 15% es el valor **por defecto**; si su proveedor tiene una tarifa especial fijada por decreto, se aplica esa.

**Y con la retención de renta:** la compra de mercancía para revender no está sujeta a retención por el art. 392 (no es honorario, comisión, servicio ni arrendamiento).""",
"ET-437-2", 2026, art="ET arts. 392, 437-1 y 437-2",
computos=[20000000, pct(20000000, 19), pct(3800000, 15), 23230000])

add("Una alcaldía me compró $15.000.000 en papelería. ¿Qué retenciones me practica?",
"""Retención de **IVA** con seguridad; la de **renta** depende del concepto.

**IVA:** la alcaldía es agente por el numeral 1 del art. 437-2 (incluye municipios). Sobre el IVA de la venta:

1. IVA al 19%: $15.000.000 × 0,19 = **$2.850.000**
2. Retención de IVA (15%, art. 437-1): **$427.500**

**Renta:** la venta de **papelería** es venta de bienes muebles, no un servicio. El art. 392 cubre honorarios, comisiones, servicios y arrendamientos, así que **no aplica** por esa vía.

**Total retenido: $427.500.** La alcaldía le consigna $17.850.000 − $427.500 = **$17.422.500**.

**Ojo con dos excepciones:**
- si usted es persona natural y la papelería es **activo fijo** suyo (no inventario), aplica el **1%** del art. 398;
- si además presta un servicio (por ejemplo, diseño del material), esa parte sí va al art. 392.

**Y con el art. 401, parágrafo:** para **inmuebles** comprados por personas jurídicas, la retención es requisito previo de la escritura. No es el caso de la papelería.""",
"ET-437-2", 2026, art="ET arts. 392, 398, 401 y 437-2",
computos=[15000000, pct(15000000, 19), pct(2850000, 15), 17850000, 17422500])

add("Contraté obra con una empresa extranjera por $500.000.000. ¿Cuánto retengo?",
"""**$5.000.000**, el 1%.

El art. 412 del ET: en los contratos **"llave en mano"** y demás de **confección de obra material**, se considera renta de fuente nacional para el contratista el **valor total del contrato**, y el contratante retiene sobre el **valor bruto** de los pagos.

**La tarifa depende del contratista:**
- **sociedades o entidades extranjeras sin domicilio**, personas naturales sin residencia o sucesiones ilíquidas de extranjeros no residentes: **1%**;
- **demás contratistas**: la tarifa de los colombianos residentes, según las normas vigentes.

**Cálculo con contratista extranjero sin domicilio:**

1. Base: $500.000.000 (valor bruto de los pagos)
2. Tarifa: 1%
3. Retención: **$5.000.000**

**Ojo con la base.** Es el **valor total del contrato**, no el AIU ni la utilidad. Y la retención se hace sobre **cada pago**, no solo al final.

**Y con la vigencia:** el art. 413 limita la aplicación a contratos **celebrados, modificados o prorrogados a partir del 24 de diciembre de 1986**.

**Además:** si hay pagos al exterior, puede haber otras retenciones por conceptos distintos (servicios técnicos, regalías).""",
"ET-412", 2026, art="ET arts. 412 y 413",
computos=[500000000, pct(500000000, 1)])

add("Pagué un flete internacional de $120.000.000 a una naviera extranjera. ¿Qué retenciones hay?",
"""Retención de renta del **5%**, y el IVA está excluido.

**Renta (art. 414-1):** los pagos por **servicios de transporte internacional** prestados por empresas **aéreas o marítimas sin domicilio** en el país están sujetos a retención del **5%**.

1. Base: $120.000.000
2. Retención: $120.000.000 × 5% = **$6.000.000**

**IVA:** el numeral 9 del art. 476 exceptúa el **transporte público o privado nacional e internacional de carga** marítimo, fluvial, terrestre y aéreo. Es un servicio **excluido**: no hay IVA ni retención de IVA.

**Compare con la tarifa general:** si el servicio fuera de **consultoría** al exterior, sería el **20%** del art. 408: $24.000.000. El transporte internacional tiene una tarifa mucho menor.

**Ojo con la condición:** la naviera debe estar **sin domicilio en el país**. Si tiene sucursal o establecimiento permanente, aplican otras reglas.

**Y con el régimen cambiario:** el art. 419 exige cumplir las regulaciones cambiarias en los pagos al exterior.""",
"ET-414-1", 2026, art="ET arts. 408, 414-1, 419 y 476",
computos=[120000000, pct(120000000, 5), pct(120000000, 20)])

add("Arrendé una máquina de construcción a una empresa extranjera por $250.000.000. ¿Retengo el 2%?",
"""**Solo si cumple cuatro condiciones** del art. 414 del ET.

Ese artículo: la retención aplicable a los pagos al exterior por **arrendamiento de maquinaria para construcción, mantenimiento o reparación de obras civiles**, que efectúen los **constructores colombianos** en desarrollo de contratos que hayan sido objeto de **licitaciones públicas internacionales**, será del **2%**.

**Las cuatro condiciones:**
1. pago **al exterior**;
2. arrendamiento de **maquinaria** para construcción, mantenimiento o reparación de obras civiles;
3. pagador: **constructor colombiano**;
4. contrato objeto de **licitación pública internacional**.

**Cálculo si cumple:** $250.000.000 × 2% = **$5.000.000**.

**Si NO cumple alguna:** aplica el **20%** del art. 408, que grava los arrendamientos a no residentes como regla general. Serían **$50.000.000**.

**La diferencia es enorme:** $45.000.000 en este ejemplo. Por eso hay que poder acreditar la licitación internacional.

**Ojo:** el artículo exige que el pago lo haga un **constructor colombiano** en desarrollo de ese contrato. Un arrendatario de otro sector no califica.""",
"ET-414", 2026, art="ET arts. 408 y 414",
computos=[250000000, pct(250000000, 2), pct(250000000, 20), 45000000])

add("Hice un leasing de un helicóptero con una empresa extranjera. ¿Qué retención aplica?",
"""**El 1%.**

El art. 408 del ET: los pagos o abonos en cuenta originados en **contratos de leasing sobre naves, helicópteros y/o aerodinos**, así como sus partes, celebrados directamente o a través de compañías de leasing con **empresas extranjeras sin domicilio** en Colombia, están sujetos a retención del **1%**.

**Cálculo.** Canon anual de $1.500.000.000:

1. Base: $1.500.000.000
2. Tarifa 1%
3. Retención: **$15.000.000**

**Compare con otras tarifas del mismo artículo:**
- rendimientos financieros de créditos de un año o más a no residentes: **15%** → $225.000.000
- consultorías y servicios técnicos: **20%**
- administración o dirección: **33%**

**La diferencia es enorme:** el 1% reconoce el carácter de leasing de un bien de transporte internacional.

**Ojo con la calificación del contrato.** El 1% es para **leasing** de naves, helicópteros y aerodinos. Un **arrendamiento simple** del mismo helicóptero va al 20% del mismo artículo.

**Y con el art. 366-2:** en el leasing interno, el tratamiento es el de rendimientos financieros. El 1% es un supuesto de **pago al exterior**.""",
"ET-408", 2026, art="ET arts. 366-2 y 408",
computos=[1500000000, pct(1500000000, 1), pct(1500000000, 15)])

add("Cedí una prima de reaseguro a una reaseguradora del exterior por $600.000.000. ¿Cuánto retengo?",
"""**$6.000.000**, el 1%.

El art. 408 del ET: los pagos o abonos en cuenta por concepto de **prima cedida por reaseguros** realizados a personas **no residentes o no domiciliadas** en el país están sujetos a retención por renta del **1%**.

**Cálculo.**

1. Base: $600.000.000
2. Tarifa 1%
3. Retención: **$6.000.000**

**Qué es.** La prima que una aseguradora colombiana cede a una reaseguradora extranjera para repartir el riesgo. Es un pago al exterior con tarifa reducida.

**Contraste con otros conceptos del mismo artículo:**
- **consultorías y servicios técnicos**: 20% → $120.000.000
- **administración o dirección**: 33%
- **intereses de créditos de un año o más**: 15%

**Ojo:** si el pago a la reaseguradora es por un concepto **distinto** (por ejemplo, servicios de administración), no aplica el 1%: se va a la tarifa de ese concepto.

**Y con el IVA:** los seguros de reaseguro para invalidez y sobrevivientes del régimen de ahorro individual están excluidos (art. 476, numeral 3). Otros seguros tienen su propio tratamiento.""",
"ET-408", 2026, art="ET arts. 408 y 476",
computos=[600000000, pct(600000000, 1), pct(600000000, 20)])

add("Pagué $90.000.000 por administración de mi filial a la casa matriz en el exterior. ¿Cuánto retengo?",
"""**$29.700.000**, el 33%.

El art. 408 del ET: los pagos por concepto de **administración o dirección** de que trata el **art. 124** del Estatuto, realizados a personas **no residentes o no domiciliadas**, están sujetos a retención del **treinta y tres por ciento (33%)**.

**Cálculo.**

1. Base: $90.000.000
2. Tarifa 33%
3. Retención: **$29.700.000**

**Por qué es tan alta.** Busca evitar la erosión de la base por servicios de gestión prestados desde el exterior a vinculadas.

**Ojo con la calificación.** No basta con llamar "administración" al contrato: la norma remite al **art. 124**, que define el supuesto. Un servicio de consultoría, aunque lo preste la matriz, va al **20%**.

**Compare:**

| Concepto | Tarifa | Sobre $90.000.000 |
|---|---|---|
| Administración o dirección | 33% | **$29.700.000** |
| Consultoría o servicio técnico | 20% | $18.000.000 |
| Presencia económica significativa | 10% | $9.000.000 |

**Y con el art. 366-1:** el techo del 30% para ingresos del exterior no limita esta tarifa, porque ese techo aplica a la facultad de crear retenciones nuevas, no a las tarifas legales existentes.""",
"ET-408", 2026, art="ET arts. 124, 366-1 y 408",
computos=[90000000, pct(90000000, 33), pct(90000000, 20), pct(90000000, 10)])

add("Pagué intereses a un acreedor del exterior por un crédito a 3 años. ¿Qué retención aplica?",
"""El **15%**.

El art. 408 del ET: los pagos por **rendimientos financieros** realizados a personas **no residentes o no domiciliadas**, originados en **créditos obtenidos en el exterior por término igual o superior a un (1) año**, o por intereses o costos financieros del canon de arrendamiento originados en contratos de leasing, están sujetos a retención del **15%** sobre el valor del pago que corresponda al interés o costo financiero.

**Cálculo.** Intereses de $200.000.000:

1. Base: el componente de interés
2. Tarifa 15%
3. Retención: **$30.000.000**

**Compare con el caso de APP:** si el crédito fuera por **8 años o más** y estuviera destinado a **proyectos de infraestructura bajo APP** de la Ley 1508 de 2012, la tarifa bajaría al **5%**: $10.000.000.

**Y con el art. 416:** los pagos de **deuda externa de la Nación y entidades públicas** no están sujetos a retención.

**Ojo con el plazo.** "Igual o superior a un año" es la condición. Un crédito de 11 meses no entra en esta regla y habría que analizar el tratamiento aplicable.""",
"ET-408", 2026, art="ET arts. 408 y 416",
computos=[200000000, pct(200000000, 15), pct(200000000, 5)])

add("Financié una APP a 10 años. ¿Los intereses pagan 15% o 5%?",
"""**5%**, si el crédito cumple las condiciones del art. 408.

El artículo: los pagos por **rendimientos financieros o intereses** a personas no residentes, originados en **créditos o valores de contenido crediticio** por término **igual o superior a ocho (8) años**, destinados a la financiación de **proyectos de infraestructura bajo el esquema de Asociaciones Público-Privadas** en el marco de la **Ley 1508 de 2012**, están sujetos a retención del **cinco por ciento (5%)**.

**Tres condiciones acumulativas:**
1. plazo **≥ 8 años**;
2. destino: **infraestructura APP** de la Ley 1508;
3. beneficiario **no residente**.

**Cálculo.** Intereses de $400.000.000:

1. Con 5%: **$20.000.000**
2. Con 15% (regla general): $60.000.000
3. **Ahorro: $40.000.000**

**Ojo con el plazo.** Si el crédito es de 7 años, no aplica el 5%: va al 15%. La diferencia de un año puede costar $40.000.000 en el ejemplo.

**Y con el destino.** Un crédito a 10 años para capital de trabajo **no** califica: tiene que ser para un proyecto de infraestructura APP.""",
"ET-408", 2026, computos=[400000000, pct(400000000, 5), pct(400000000, 15), 40000000])

add("Una plataforma extranjera me cobró $24.000.000 al año. ¿Retengo el 10%?",
"""**Sí, si la plataforma tiene presencia económica significativa** en Colombia.

El art. 408 del ET: los pagos por **venta de bienes y/o prestación de servicios** realizada por personas **no residentes o entidades no domiciliadas** en el país **con presencia económica significativa** en Colombia, a favor de clientes ubicados en el territorio nacional, que **no se enmarquen en los demás supuestos** de ese artículo, están sujetos a una tarifa del **10%** sobre el **valor total del pago**.

**Cálculo.**

1. Base: $24.000.000
2. Tarifa 10%
3. Retención: **$2.400.000**

**Quién la practica.** El parágrafo 2 del artículo designa como agentes, entre otros, a las **emisoras de tarjetas**, los **vendedores de tarjetas prepago**, los **recaudadores de efectivo**, las **pasarelas de pago** y los agentes del art. 368.

**Ojo con dos condiciones:**
1. que haya **presencia económica significativa** (concepto del artículo, no cualquier plataforma);
2. que el pago **no encaje en otro supuesto** del art. 408. Si es una consultoría o un servicio técnico, va al **20%**.

**Y con el IVA:** el parágrafo 3 del art. 420 ubica en Colombia los servicios e intangibles del exterior cuando el destinatario tiene aquí su sede. Puede haber IVA además de la retención.""",
"ET-408", 2026, art="ET arts. 368, 408 y 420",
computos=[24000000, pct(24000000, 10)])

add("Contraté un profesor extranjero por 5 meses. ¿Aplica el 7%?",
"""**No.** El art. 409 del ET exige un contrato de **máximo 4 meses**.

El texto: en el caso de **profesores extranjeros sin residencia** en el país, contratados por **períodos no superiores a cuatro (4) meses** por instituciones de educación superior aprobadas por el ICFES, únicamente se causará impuesto a la tarifa del **7%**.

**Con 5 meses**, no se cumple la condición. Hay que ir a las tarifas generales:
- **art. 392** si el pago es a un residente: 10% en honorarios (no obligado a declarar);
- **art. 408** si es pago al exterior: **20%** para consultorías y servicios técnicos.

**Ejemplo.** Honorarios de $20.000.000:

| Escenario | Tarifa | Retención |
|---|---|---|
| Contrato de 4 meses o menos | 7% | $1.400.000 |
| Contrato de 5 meses, pago al exterior | 20% | $4.000.000 |

**La diferencia:** $2.600.000. Por eso la duración del contrato es determinante.

**Ojo:** el artículo también exige que la institución esté **aprobada por el ICFES**. Sin eso, tampoco aplica el 7%.""",
"ET-409", 2026, art="ET arts. 392, 408 y 409",
computos=[20000000, pct(20000000, 7), pct(20000000, 20), 2600000])

add("Un colocador de chance vendió $500.000 en un día. ¿Le retienen?",
"""**Sí**, porque superó el umbral de 5 UVT.

El art. 401-1 del ET: los ingresos de los **colocadores independientes** están sometidos a retención por renta al **3%**, y esa retención **solo se aplica cuando los ingresos diarios excedan de 5 UVT**.

**El umbral en 2026:** """ + conv(5) + """

**Cálculo.**

1. Ingresos del día: $500.000
2. Supera el umbral de $262.000
3. Retención: $500.000 × 3% = **$15.000**

**Quién retiene:** las **empresas operadoras o distribuidoras de juegos de suerte y azar** (art. 401-1).

**Ojo con la periodicidad.** El umbral es **diario**. Un colocador que vende $200.000 cada día nunca lo supera, aunque sume $6.000.000 al mes.

**Y con el día siguiente.** Si al día siguiente vende $250.000, no hay retención ese día, porque no superó los $262.000.

**Compare con el premio:** el art. 404-1 tiene otro umbral (48 UVT) para la retención sobre premios. Son reglas distintas: una grava al colocador, la otra al ganador.""",
"ET-401-1", 2026, art="ET arts. 401-1 y 404-1",
computos=[500000, uvt(5, 2026), pct(500000, 3), 200000, 6000000, 250000])

add("Me despidieron con una indemnización de $60.000.000 y ganaba $15.000.000. ¿Cuánto me retienen?",
"""**$12.000.000**, el 20%.

El art. 401-3 del ET: las **indemnizaciones derivadas de una relación laboral** están sometidas a retención del **20%** para trabajadores que devenguen ingresos **superiores a 204 UVT**.

**El umbral en 2026:** """ + conv(204) + """

**Su caso:** gana $15.000.000, que supera los $10.684.000. Entonces aplica.

**Cálculo.**

1. Indemnización: $60.000.000
2. Tarifa: 20%
3. Retención: **$12.000.000**
4. Neto: $48.000.000

**Compare con un salario menor.** Si ganara $9.000.000 (bajo el umbral), no habría retención del 20% sobre la indemnización.

**Ojo con qué se mide.** La condición es el **ingreso del trabajador**, no el monto de la indemnización. Por eso una indemnización pequeña a un ejecutivo queda gravada, y una grande a un operario puede no estarlo.

**Y con la exención del art. 206:** las indemnizaciones por **accidente de trabajo o enfermedad** y por **maternidad** tienen exención (hasta el mínimo legal). La indemnización por **despido** no está en esa lista.""",
"ET-401-3", 2026, art="ET arts. 206 y 401-3",
computos=[60000000, 15000000, uvt(204, 2026), pct(60000000, 20)])

add("Me pagaron una indemnización desde el exterior. ¿Hay retención?",
"""**Sí**, si el beneficiario es extranjero sin residencia y no es salarial ni de demanda contra el Estado.

El art. 401-2 del ET: los pagos por **indemnizaciones diferentes** a:
- las **indemnizaciones salariales**, y
- las percibidas por **nacionales** como resultado de **demandas contra el Estado** (arts. 45 y 223),

están sometidos a retención por renta **a la tarifa que el artículo señala**, si los beneficiarios son **extranjeros sin residencia** en el país.

**Fíjese en lo que el artículo no trae:** la tarifa aparece como un dato que la fuente consultada **no muestra completa**. Por eso aquí no se afirma un porcentaje.

**Ejemplo.** Indemnización de $50.000.000 a una sociedad extranjera sin domicilio:

1. Hay sujeción a retención
2. La tarifa debe confirmarse en la versión vigente del artículo
3. Sin ese dato, no se puede calcular el monto

**Ojo con las exclusiones.** Si la indemnización es **salarial**, no entra por el art. 401-2. Y si es de un **nacional** por demanda contra el Estado, tampoco.

**Y con el art. 406:** ese artículo confirma el deber de retener sobre rentas de fuente nacional pagadas a extranjeros sin domicilio.""",
"ET-401-2", 2026, art="ET arts. 45, 223, 401-2 y 406",
computos=[50000000])

add("Gané un carro en una rifa. ¿Cómo pago la retención?",
"""Con el **valor del plan de premios**, y puede pagarla hasta en **seis meses** con garantía.

El art. 403 del ET: para efectos del artículo anterior, los **premios en especie** tendrán el valor que se les asigne en el **respectivo plan de premios**, el cual **no podrá ser inferior al valor comercial**. Y en ese caso, el monto de la retención **podrá cancelarse dentro de los seis meses siguientes** a la causación de la ganancia, **previa garantía** constituida en la forma que establezca el reglamento.

**Ejemplo.** Carro avaluado en $90.000.000:

1. Valor: el del plan de premios (mínimo el comercial) = $90.000.000
2. Retención del 10% (ganancia ocasional, art. 415): **$9.000.000**
3. Plazo: hasta **6 meses** desde la causación
4. Requisito: **garantía**

**Ojo con el umbral.** El art. 404-1 exige que el pago supere **48 UVT** (""" + conv(48) + """ en 2026) para que haya retención. Los $90.000.000 lo superan.

**Y sin garantía:** no se accede al plazo, y aplica la regla general del art. 402 (retención al momento del pago).""",
"ET-403", 2026, art="ET arts. 402, 403, 404-1 y 415",
computos=[90000000, pct(90000000, 10), uvt(48, 2026)])

_r120 = ret_dividendos(120000000)
add("Recibí $120.000.000 de dividendos. ¿Cuánto me retienen con la tabla?",
f"""**${money(_r120[0])}**, calculado en UVT sobre el exceso del umbral.

**El umbral.** 1.090 UVT en 2026: {conv(1090)}

**La tabla del parágrafo del art. 242:**
- de 0 a 1.090 UVT: tarifa marginal **0%**, retención **0%**;
- más de 1.090 UVT: tarifa marginal **15%**, sobre el exceso.

**Cálculo exacto, como opera la norma (en UVT).**

1. UVT enteras del dividendo: $120.000.000 ÷ $52.374 = **{money(_r120[1])} UVT**
2. Exceso sobre 1.090: {money(_r120[1])} − 1.090 = **{money(_r120[2])} UVT**
3. Ese exceso en pesos: {money(_r120[2])} × $52.374 = **${money(_r120[3])}**
4. Retención: ${money(_r120[3])} × 15% = **${money(_r120[0])}**

**El atajo en pesos da otra cifra.** Si se resta el umbral ya redondeado ($57.088.000) y se aplica el 15% sobre el exceso en pesos:

1. $120.000.000 − $57.088.000 = $62.912.000
2. $62.912.000 × 15% = **${money(pct(62912000, 15))}**

**Por qué difieren.** El umbral de 1.090 UVT vale $57.087.660 exactos, pero el art. 868 lo aproxima a $57.088.000. El atajo en pesos arrastra esos ${money(57088000 - uvt(1090, 2026).raw)} de redondeo. **Para declarar, use el cálculo en UVT.**

**Y con el fraccionamiento:** la tabla aplica **independientemente del número de cuotas** en que se fraccione el pago.""",
"ET-242", 2026, computos=[120000000, uvt(1090, 2026), _r120[0], _r120[1],
                          _r120[2], _r120[3], pct(62912000, 15),
                          57088000 - uvt(1090, 2026).raw])

add("Me pagaron rendimientos de un CDT a 6 años. ¿Retención del 4%?",
"""**Sí, si el título cumple las condiciones del art. 397-1.**

Ese artículo: la tarifa del **4%** aplica a los rendimientos financieros de **títulos emitidos por entidades vigiladas por la Superintendencia Bancaria** o de **títulos de deuda pública**, cuyo **período de redención no sea inferior a cinco (5) años**.

**Cálculo.** Rendimientos de $8.000.000:

1. Base: $8.000.000
2. Tarifa 4%
3. Retención: **$320.000**

**Compare con la tarifa general:** los rendimientos del art. 395 se rigen por la tarifa que fije el Gobierno. Si esa tarifa fuera del 7%, la retención sería $560.000.

**Dos condiciones:**
1. que el emisor sea **entidad vigilada** o se trate de **deuda pública**;
2. que el plazo de redención sea **de 5 años o más**.

**Ojo:** un CDT a 4 años no califica, aunque sea de un banco vigilado. Y un título de una entidad no vigilada tampoco, aunque sea a 10 años.

**Y con el art. 397:** si el título es **con descuento**, la causación ocurre en la **enajenación**, no en el vencimiento.""",
"ET-397-1", 2026, art="ET arts. 395, 397 y 397-1",
computos=[8000000, pct(8000000, 4), pct(8000000, 7)])

add("Vendo un local comercial por $400.000.000. ¿Cuánto me retienen y dónde lo pago?",
"""**$4.000.000**, el 1%, y se paga **antes** de la escritura, ante notario.

El art. 398 del ET: los ingresos de **personas naturales** por **enajenación de activos fijos** están sometidos a retención del **1%** del valor de la enajenación, que **debe cancelarse previamente** a la enajenación: **ante el notario** en el caso de bienes raíces.

**Cálculo.**

1. Valor de venta: $400.000.000
2. Tarifa 1%
3. Retención: **$4.000.000**

**Quién la paga.** Si el comprador es **persona jurídica**, el parágrafo del art. 401 exige que pague con **recibo oficial** y que el **notario verifique** el pago como requisito previo a la escritura.

**Si el comprador es persona natural:** se aplica el art. 398, con el pago previo ante notario, sin la exigencia de verificación por recibo oficial.

**Ojo con dos excepciones:**
- **art. 399:** reducción del porcentaje si la casa o apartamento de habitación se adquirió antes de 1987;
- **art. 400:** VIS, sin exigencia de retención para la escritura.

**Y con el IVA:** la venta de un activo fijo está excluida del IVA por el parágrafo 1 del art. 420, salvo las excepciones que allí se indican. No confunda las dos cosas.""",
"ET-398", 2026, art="ET arts. 398, 399, 400, 401 y 420",
computos=[400000000, pct(400000000, 1)])

add("Un cliente me pagó $8.000.000 por un servicio y no me retuvo. ¿Puedo pedirle que lo haga?",
"""**Puede pedírselo, pero la obligación es de él, no suya.**

El art. 375 del ET obliga a efectuar la retención a los agentes que, por sus funciones, intervengan en las operaciones. Si su cliente es agente por ese concepto, **debe** retener.

**Qué pasa si no lo hizo:**
1. el cliente responde ante la DIAN por la suma que debió retener (art. 370);
2. usted debe declarar el ingreso completo, sin esa retención que imputar;
3. su saldo a pagar será mayor.

**Ejemplo.** Servicio de $8.000.000 con retención del 6% no practicada:

1. Retención que debió hacerse: **$480.000**
2. Usted declara los $8.000.000 completos
3. No tiene los $480.000 que imputar
4. Paga $480.000 más de impuesto (salvo otras deducciones)

**Ojo:** no es una situación que usted pueda "arreglar" emitiendo un documento. La retención la practica el agente.

**Y con el IVA:** la misma lógica aplica a la retención de IVA (art. 437-3): el agente responde por las sumas que estaba obligado a retener.""",
"ET-375", 2026, art="ET arts. 370, 375 y 437-3",
computos=[8000000, pct(8000000, 6), 480000])

add("¿Cuánto me retienen si facturo $6.000.000 de honorarios y $4.000.000 de servicios?",
"""**$840.000** en total, si es no obligado a declarar.

**Honorarios (art. 392):** **10%**.
`$6.000.000 × 10% = $600.000`

**Servicios (art. 392):** **6%**.
`$4.000.000 × 6% = $240.000`

**Total: $840.000**

**Fíjese en que no se aplica una sola tarifa al total.** Si se aplicara el 6% a los $10.000.000, serían $600.000: $240.000 menos de lo debido. Y si se aplicara el 10%, serían $1.000.000: $160.000 de más.

**Por qué importa la separación.** La factura debe discriminar los conceptos, y la retención se calcula por cada uno.

**Ojo con la condición del beneficiario.** Si estuviera **obligado a declarar**, las tarifas del 10% y 6% no aplican: rige la que señale el Gobierno para cada concepto.

**Y con el tope:** para honorarios, comisiones y arrendamientos el máximo es **20%**; para servicios no profesionales, **15%**.""",
"ET-392", 2026, art="ET arts. 365 y 392",
computos=[6000000, 4000000, pct(6000000, 10), pct(4000000, 6),
          840000, pct(10000000, 6), pct(10000000, 10), 240000, 160000])

add("Mi empresa le pagó $3.000.000 de arriendo a una persona natural. ¿Retiene?",
"""**Sí**, si la empresa es agente por ese concepto.

El art. 392 del ET somete a retención los pagos por **arrendamientos** que hagan **personas jurídicas y sociedades de hecho**, con un techo del **20%**.

**Cálculo.** Arriendo de $3.000.000:

1. Base: $3.000.000
2. Tarifa: la vigente para arrendamientos (máximo 20%)
3. Si la tarifa aplicable fuera del 3,5%: **$105.000**

**Ojo con la certificación.** Si hay **intermediación** (inmobiliaria), el art. 394 exige que quien recibe el pago **expida certificado** con nombre y NIT del **beneficiario**, y que la consignación se haga **a nombre del beneficiario**.

**Y con la declaración del arrendador.** Si es persona natural, debe declarar ese ingreso como **renta de capital** (art. 335, numeral 2) y puede restar los costos y gastos imputables (art. 336, numeral 4).

**Compare con el art. 401:** si el arrendador no está obligado a declarar y el pago no encaja en el art. 392, podría aplicar el **3,5%**. Pero el arrendamiento sí está en el art. 392, así que manda esa regla.""",
"ET-392", 2026, art="ET arts. 335, 336, 392, 394 y 401",
computos=[3000000, pct(3000000, 3.5)])

add("Le pagué $2.000.000 de intereses a un particular. ¿Debo retener?",
"""**Depende de si usted es agente por ese concepto.**

**La regla del art. 395** está dirigida a **personas jurídicas y sociedades de hecho**: establece retención sobre los pagos por **rendimientos financieros** que esas entidades efectúen.

**Si usted es persona jurídica:** sí debe retener, a la tarifa que fije el Gobierno para rendimientos financieros.

**Si usted es persona natural no comerciante:** el art. 395 no lo cobija.

**La excepción del art. 368-2:** las personas naturales **comerciantes** que superaron **30.000 UVT** el año anterior (""" + conv(30000) + """ en 2026) también deben retener, y ese artículo incluye expresamente los conceptos del **art. 395**.

**Ejemplo.** Persona jurídica que paga $2.000.000 de intereses:

1. Base: $2.000.000 (valor bruto, art. 396)
2. Tarifa: la vigente para rendimientos financieros
3. Si fuera del 7%: **$140.000**

**Ojo con la base.** El art. 396 permite aplicar los porcentajes sobre el **valor bruto** del rendimiento, sin descontar comisiones ni gastos.""",
"ET-395", 2026, art="ET arts. 368-2, 395 y 396",
computos=[2000000, uvt(30000, 2026), pct(2000000, 7)])

add("¿Cuánto retengo si le pago $100.000.000 a un proveedor del exterior por un servicio que no sé cómo clasificar?",
"""**No hay una respuesta única: depende de la clasificación.**

El art. 408 del ET tiene tarifas distintas según el concepto:

| Concepto | Tarifa | Sobre $100.000.000 |
|---|---|---|
| Consultoría, servicio técnico, asistencia técnica | **20%** | $20.000.000 |
| Regalías, software, know-how, propiedad industrial | **20%** | $20.000.000 |
| Administración o dirección (art. 124) | **33%** | $33.000.000 |
| Presencia económica significativa | **10%** | $10.000.000 |
| Intereses de crédito de 1 año o más | **15%** | $15.000.000 |
| Leasing de naves, helicópteros, aerodinos | **1%** | $1.000.000 |
| Prima cedida de reaseguros | **1%** | $1.000.000 |

**Y hay dos tarifas fuera del art. 408:**
- **transporte internacional** (art. 414-1): **5%**;
- **arrendamiento de maquinaria** en licitación internacional (art. 414): **2%**.

**Cómo se resuelve.** Hay que leer el contrato y calificar la prestación. Si es asesoría profesional, es consultoría (20%). Si es gestión de la operación de la filial, es administración (33%).

**Ojo con el parágrafo:** si el beneficiario está en una **jurisdicción no cooperante**, aplica la **tarifa general de renta para personas jurídicas**, sin importar el concepto.

**Y con el art. 415:** el 15% residual solo aplica si ningún artículo anterior cubre el pago.""",
"ET-408", 2026, art="ET arts. 408, 414, 414-1 y 415",
computos=[100000000, pct(100000000, 20), pct(100000000, 33),
          pct(100000000, 10), pct(100000000, 15), pct(100000000, 1)])

add("Una fundación me pidió una donación. ¿La donación tiene retención?",
"""**La donación que usted hace no genera retención**, porque no es un pago por un concepto gravado.

**Qué dice la fuente:**
- el art. 401 grava pagos "**susceptibles de constituir ingreso tributario**" para el beneficiario;
- el art. 392 cubre honorarios, comisiones, servicios y arrendamientos;
- el art. 415 cubre "los demás casos" de conceptos no contemplados.

**Una donación no es contraprestación de un servicio ni un rendimiento.** No encaja en los conceptos de retención.

**Ojo con el otro lado.** Para la **fundación**, la donación puede ser un ingreso con tratamiento especial, y para **usted** puede tener efectos en renta (deducción, si cumple requisitos). Esos efectos están en normas que **no forman parte de la fuente consultada**.

**Y con el caso distinto de la donación en especie.** Si usted dona **mercancía de su inventario**, el art. 421, literal a), considera eso una **venta** para efectos de IVA (transferencia de dominio a título gratuito). Ahí sí hay IVA, y la base es el valor comercial (art. 463).

**Conclusión:** la donación en dinero no lleva retención; la donación de inventario puede llevar IVA.""",
"ET-401", 2026, art="ET arts. 392, 401, 415, 421 y 463")

add("¿Qué pasa si el beneficiario no me dice si está obligado a declarar?",
"""**Debe aplicar la tarifa que corresponda a la condición real**, y puede pedir la información.

**Por qué importa.** El art. 392 del ET tiene tarifas distintas:
- **no obligados a declarar**: 10% honorarios y comisiones, 6% servicios;
- **obligados a declarar**: la que señale el Gobierno.

**Ejemplo.** Honorarios de $10.000.000:

1. Si es no obligado: 10% = **$1.000.000**
2. Si es obligado: la tarifa del Gobierno (que el artículo no fija)

**Qué hacer en la práctica:**
1. **solicitar por escrito** al beneficiario su condición tributaria;
2. conservar esa manifestación como soporte;
3. si no la obtiene, aplicar la tarifa que corresponda según la información disponible.

**Ojo con el art. 401.** Ese artículo fija el **3,5%** para no obligados a declarar en los conceptos residuales, y el art. 415 el **15%** para los demás. La misma lógica de condición aplica.

**Y con la responsabilidad:** si retiene de menos por una condición mal informada, el agente responde por la diferencia (art. 370).

**Recomendación:** deje constancia escrita de la condición del beneficiario en el expediente del pago.""",
"ET-392", 2026, art="ET arts. 370, 392, 401 y 415",
computos=[10000000, pct(10000000, 10)])

add("Me equivoqué de tarifa y retuve de menos. ¿Qué hago?",
"""Corregir la declaración de retenciones del período y asumir la diferencia.

**Qué pasó.** Aplicó una tarifa menor a la que correspondía. El beneficiario recibió más dinero del que debía, y usted consignó menos.

**Quién responde.** El art. 370 del ET: no realizada la retención (o realizada mal), el agente **responde por la suma que está obligado a retener**, sin perjuicio de su **derecho de reembolso** contra el contribuyente.

**Ejemplo.** Servicio de $20.000.000 donde correspondía el 6% y aplicó el 3,5%:

1. Retención correcta: $20.000.000 × 6% = **$1.200.000**
2. Retención practicada: $20.000.000 × 3,5% = **$700.000**
3. Diferencia: **$500.000**

**Qué hacer:**
1. corregir la declaración de retenciones del período;
2. consignar la diferencia con intereses (art. 377);
3. evaluar si puede recuperar del beneficiario, según el vínculo contractual.

**Ojo con el procedimiento de corrección.** Está en normas de procedimiento que **no forman parte de la fuente consultada**, así que aquí se identifica la necesidad, no el trámite.

**Y con las sanciones:** el art. 371 prevé solidaridad entre la persona que ejecuta la retención y la empresa.""",
"ET-370", 2026, art="ET arts. 370, 371 y 377",
computos=[20000000, pct(20000000, 6), pct(20000000, 3.5), 500000])
