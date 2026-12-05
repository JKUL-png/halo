# -*- coding: utf-8 -*-
"""Lote 4: IVA - retencion, determinacion y descontables (34 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿En qué momento se practica la retención de IVA?",
"""En el **momento del pago o del abono en cuenta, lo que ocurra primero**.

El art. 437-1 del ET lo dice al crear la retención en el IVA: "deberá practicarse en el momento en que se realice el pago o abono en cuenta, lo que ocurra primero".

**Por qué importa.** No coincide necesariamente con la causación del impuesto. Una cosa es cuándo se causa el IVA (art. 429) y otra cuándo se retiene. Puede causarse en la factura y retenerse semanas después, al pagar.

**Ejemplo.** Factura del 10 de marzo por $1.000.000 más IVA de $190.000, pagada el 5 de abril. El IVA se causó en marzo; la retención se practica en abril, cuando se paga.

**Quién retiene.** El agente de retención del art. 437-2 (entidades estatales, grandes contribuyentes, emisoras de tarjetas, entre otros).""",
"ET-437-1", 2026, art="ET arts. 429, 437-1 y 437-2", computos=[pct(1000000, 19)])

add("¿Puede el Gobierno bajar la tarifa de retención de IVA a una empresa?",
"""**Sí.** El art. 437-1 del ET lo autoriza expresamente.

Después de fijar el techo del 50% y la tarifa por defecto del 15%, el artículo agrega: sin perjuicio de lo anterior, el Gobierno Nacional **podrá disminuir la tarifa de retención en la fuente del IVA para aquellos responsables que en los últimos seis (6) períodos consecutivos hayan arrojado saldos a favor** en sus declaraciones de ventas.

**La lógica.** Si una empresa acumula saldo a favor, retenerle IVA agrava el problema de liquidez. La norma permite aliviar ese efecto.

**Qué no dice.** No fija un porcentaje ni un procedimiento: remite a lo que determine el Gobierno. Tampoco obliga a concederla; es una facultad ("podrá").

**Relación con el art. 485**, parágrafo: los saldos a favor por excesos de descontables por diferencia de tarifa tienen su propia regla de compensación o devolución.""",
"ET-437-1", 2026, art="ET arts. 437-1 y 485")

add("¿Cuándo la retención de IVA es del 100%?",
"""El art. 437-1 del ET tiene dos parágrafos que llevan la retención al **100% del IVA**:

**Parágrafo 1:** en las prestaciones de servicios gravados de los **numerales 3 y 8 del art. 437-2**, la retención es equivalente al **100%** del valor del impuesto.

**Parágrafo 2:** en los bienes de los **arts. 437-4 (chatarra) y 437-5 (tabaco)**, la retención también equivale al **100%** del impuesto.

**Ejemplo.** Servicio gravado de $2.000.000:

1. IVA al 19% (art. 468, 2026): $380.000
2. Retención al 100% del IVA: **$380.000**
3. Neto a girar: $2.000.000 + $380.000 − $380.000 = **$2.000.000**

**Contraste.** En el caso general la retención es del 15% del IVA ($57.000 en el ejemplo) y el responsable recibe $2.323.000.

Fíjese en que el 100% se aplica **sobre el impuesto**, no sobre el valor del servicio.""",
"ET-437-1", 2026, art="ET arts. 437-1, 437-2, 437-4 y 437-5", computos=[pct(2000000, 19), pct(380000, 15)])

add("Le vendo a una alcaldía. ¿La alcaldía es agente de retención de IVA?",
"""**Sí.** El numeral 1 del art. 437-2 del ET incluye a las entidades estatales, y su lista es amplia:

- la **Nación**, los **departamentos**, el **distrito capital** y los **distritos especiales**;
- las **áreas metropolitanas**, las **asociaciones de municipios** y los **municipios**;
- los **establecimientos públicos**, las **empresas industriales y comerciales del Estado** y las **sociedades de economía mixta** con participación estatal superior al **50%**;
- las entidades descentralizadas directas e indirectas;
- las demás personas jurídicas con participación pública mayoritaria, cualquiera sea su denominación, en todos los órdenes y niveles;
- en general, los organismos o dependencias del Estado con capacidad para celebrar contratos.

**Consecuencia.** Al pagarle, la entidad debe practicar la retención de IVA del art. 437-1: por defecto el 15% del impuesto, salvo tarifa especial.

**Ojo:** el 50% se refiere a la participación en sociedades de economía mixta, no a la tarifa de retención.""",
"ET-437-2", 2026, art="ET arts. 437-1 y 437-2")

add("Soy gran contribuyente. ¿Debo retener IVA en mis compras?",
"""**Sí.** El numeral 2 del art. 437-2 del ET designa como agentes retenedores de IVA a **quienes estén catalogados como grandes contribuyentes por la DIAN, sean o no responsables del IVA**, y a los que mediante resolución de la DIAN se designen como agentes de retención en el IVA.

Fíjese en el detalle: **"sean o no responsables del IVA"**. Un gran contribuyente que no sea responsable del impuesto igualmente retiene cuando adquiere bienes o servicios gravados.

**Ejemplo.** Compra de $5.000.000 más IVA de $950.000 (19%, art. 468, 2026):

1. IVA facturado: $950.000
2. Retención por defecto (15% del IVA, art. 437-1): $142.500
3. Pago al proveedor: $5.950.000 − $142.500 = $5.807.500

**Ojo:** la retención no es un costo para el comprador; se declara y se consigna, y el proveedor la imputa en su declaración de IVA (art. 484-1).""",
"ET-437-2", 2026, art="ET arts. 437-1, 437-2 y 484-1", computos=[pct(5000000, 19), pct(950000, 15), 5807500])

add("Un cliente me paga con tarjeta. ¿Quién retiene el IVA?",
"""La **entidad emisora de la tarjeta de crédito o débito**, o la entidad adquirente o pagadora que intervenga.

El numeral 5 del art. 437-2 del ET incluye como agentes retenedores de IVA a las **entidades emisoras de tarjetas de crédito y débito y sus asociaciones**, en el momento del pago o abono en cuenta a las personas o establecimientos afiliados. Y precisa que el valor del impuesto **no hace parte de la base para determinar las comisiones** que cobra la tarjeta.

Además, cuando los pagos a los afiliados se realizan por intermedio de **entidades adquirentes o pagadoras**, la retención debe practicarla **dichas entidades**.

**Ejemplo.** Venta con tarjeta por $1.000.000 más IVA de $190.000:

1. IVA: $190.000
2. Retención por defecto (15%, art. 437-1): $28.500
3. La comisión de la tarjeta se calcula sobre $1.000.000, no sobre $1.190.000

**Consecuencia:** el comercio recibe el neto ya con la retención practicada por la entidad.""",
"ET-437-2", 2026, art="ET arts. 437-1 y 437-2", computos=[pct(1000000, 19), pct(190000, 15)])

add("Vendí un avión a la Aerocivil. ¿Hay retención especial de IVA?",
"""**Sí, del 100% del IVA.**

El numeral 6 del art. 437-2 del ET designa como agente retenedor de IVA a la **Unidad Administrativa de Aeronáutica Civil**, por el **100% del impuesto sobre las ventas que se cause en la venta de aerodinos**.

**Ejemplo.** Venta de aerodino por $800.000.000:

1. IVA al 19% (art. 468, 2026): $152.000.000
2. Retención del 100% del IVA: **$152.000.000**
3. Neto a girar al vendedor: $800.000.000

**Recuerde** que en aerodinos el vendedor ocasional también es responsable (art. 437, literal b) y que el parágrafo 1 del art. 420 los exceptúa de la regla que excluye los activos fijos. Por eso la venta de un avión puede llevar IVA aunque sea ocasional.

**Contraste:** la retención general del art. 437-1 es del 15% del IVA por defecto; aquí el numeral 6 del 437-2 la lleva al 100%.""",
"ET-437-2", 2026, art="ET arts. 420, 437, 437-1 y 437-2", computos=[pct(800000000, 19)])

add("No practiqué una retención de IVA que me correspondía. ¿Quién responde?",
"""**Usted, como agente de retención.**

El art. 437-3 del ET: los agentes de retención del IVA **responderán por las sumas que estén obligados a retener**. Y agrega que las sanciones impuestas al agente por incumplir sus deberes son de su **exclusiva responsabilidad**.

**Qué implica.** La obligación no se extingue porque el proveedor haya declarado: el agente responde por lo que debió retener y no retuvo.

**Paralelo en renta.** El art. 370 del ET tiene la misma lógica: no realizada la retención, el agente responde por la suma que estaba obligado a retener, sin perjuicio de su derecho de reembolso contra el contribuyente cuando satisfaga la obligación.

**Diferencia con el art. 372.** Ese artículo regula la solidaridad cuando la retención **sí se efectuó**: allí el agente es el único responsable ante el fisco, salvo los casos de vinculación económica que el mismo artículo enumera.

**Conclusión práctica.** Retener mal o no retener expone al agente; hacerlo bien lo protege.""",
"ET-437-3", 2026, art="ET arts. 370, 372 y 437-3")

add("Vendo chatarra a una siderúrgica. ¿Cómo funciona el IVA?",
"""El art. 437-4 del ET tiene una regla especial.

**Cuándo se genera.** El IVA causado en la venta de **chatarra** identificada con la nomenclatura arancelaria andina **72.04, 74.04 y 76.02** se genera **cuando es vendida a las siderúrgicas**.

**Quién retiene.** El IVA generado es **retenido en el 100% por la siderúrgica**.

**Descuento.** El impuesto generado **da derecho a impuestos descontables** en los términos del art. 485.

**Ejemplo.** Venta de chatarra por $10.000.000:

1. IVA al 19% (art. 468, 2026): $1.900.000
2. Retención del 100% por la siderúrgica: $1.900.000
3. Neto que recibe el vendedor: $10.000.000

**Definición.** El parágrafo 1 del artículo considera **siderúrgica** a las empresas cuya actividad económica principal esté registrada en la actividad que allí se indica.

**Consecuencia.** El vendedor no recibe el IVA, pero tampoco lo pierde: lo imputa como retención en su declaración.""",
"ET-437-4", 2026, art="ET arts. 437-4 y 485", computos=[pct(10000000, 19)])

add("Vendo tabaco en rama a una tabacalera. ¿Quién retiene el IVA?",
"""La **empresa tabacalera**, por el **100% del IVA**.

El art. 437-5 del ET: el IVA causado en la venta de **tabaco en rama o sin elaborar y desperdicios de tabaco** identificados con la nomenclatura arancelaria andina **24.01** se genera cuando esos bienes son vendidos a la **industria tabacalera** por parte de productores. El IVA generado **será retenido en el 100% por la empresa tabacalera**.

Y el impuesto generado **da derecho a impuestos descontables** conforme al art. 485.

**Ejemplo.** Venta de tabaco en rama por $8.000.000:

1. IVA al 19% (art. 468, 2026): $1.520.000
2. Retención del 100%: $1.520.000
3. Neto recibido: $8.000.000

**Dos condiciones:** que el bien sea de la partida **24.01** y que el comprador sea **industria tabacalera**. Una venta a un intermediario distinto no activa la regla.

**Relación con el art. 437-1**, parágrafo 2: confirma que en estos bienes la retención equivale al 100% del impuesto.""",
"ET-437-5", 2026, art="ET arts. 437-1, 437-5 y 485", computos=[pct(8000000, 19)])

add("Me retuvieron IVA. ¿Cómo lo recupero?",
"""Lo lleva como **menor valor del saldo a pagar o mayor valor del saldo a favor** en su declaración de IVA.

El art. 484-1 del ET: los responsables del IVA sujetos a la retención del art. 437-1 podrán llevar el monto del impuesto que les fue retenido **como menor valor del saldo a pagar o mayor valor del saldo a favor**, en la declaración del período **en el cual se efectuó la retención**, o en la correspondiente a **cualquiera de los dos períodos fiscales inmediatamente siguientes**.

**Ejemplo.** IVA generado de $5.000.000, descontable de $1.000.000 y retención de $600.000:

1. Saldo antes de retención: $5.000.000 − $1.000.000 = $4.000.000
2. Menos retención: $4.000.000 − $600.000 = **$3.400.000 a pagar**

**Plazo.** Tiene tres períodos para imputarla (el de la retención y los dos siguientes); si no lo hace, pierde la oportunidad.

**Soporte.** Necesita el certificado de retención del agente para acreditarla.""",
"ET-484-1", 2026, art="ET arts. 437-1 y 484-1", computos=[pct(5000000, 19), 3400000])

add("¿Cómo se determina el IVA a pagar de un responsable del régimen común?",
"""Por la **diferencia entre el IVA generado y los impuestos descontables**.

El art. 483 del ET, literal a: en el caso de venta y prestación de servicios, el impuesto se determina por la diferencia entre el **impuesto generado por las operaciones gravadas** y los **impuestos descontables legalmente autorizados**.

**Fórmula:** `IVA a pagar = IVA generado − IVA descontable`

**Ejemplo.**
1. Ventas gravadas: $100.000.000 → IVA generado al 19% = $19.000.000
2. Compras con IVA descontable: $40.000.000 → IVA descontable = $7.600.000
3. IVA a pagar: $19.000.000 − $7.600.000 = **$11.400.000**

**Si el descontable supera el generado**, el resultado es un **saldo a favor**, que se imputa en períodos siguientes o se solicita en devolución o compensación según las reglas aplicables.

**Literal b, importaciones:** en la importación el impuesto se determina aplicando la tarifa sobre la base gravable de cada operación.""",
"ET-483", 2026, computos=[pct(100000000, 19), pct(40000000, 19), pct(100000000, 19) - pct(40000000, 19)])

add("Me devolvieron mercancía que ya había facturado con IVA. ¿Puedo descontar ese IVA?",
"""**Sí.** El art. 484 del ET permite disminuir el impuesto generado en esos casos.

Del impuesto generado se deducirá:
- **literal a:** el impuesto que resulte de aplicar al valor de la operación atribuible a **bienes recibidos en devolución** en el período, la tarifa a la que estuvo sujeta la respectiva venta;
- **literal b:** el impuesto sobre el valor de **ventas o prestaciones anuladas, rescindidas o resueltas** en el período, a la tarifa que en su momento aplicó.

**Ejemplo.** Venta de $10.000.000 al 19% devuelta en el mismo período:

1. IVA de la venta original: $1.900.000
2. Deducción por devolución: **$1.900.000**
3. Se resta del IVA generado del período

**Condición.** Las deducciones solo proceden si las devoluciones, anulaciones, rescisiones y resoluciones están **debidamente respaldadas en la contabilidad** del responsable.

**Ojo:** en devoluciones parciales, la deducción se calcula sobre la proporción del valor que corresponda.""",
"ET-484", 2026, computos=[pct(10000000, 19)])

add("¿Qué IVA puedo descontar?",
"""El art. 485 del ET enumera los impuestos descontables:

a) el **IVA facturado al responsable** por la adquisición de **bienes corporales muebles y servicios**;
b) el **IVA pagado en la importación** de bienes corporales muebles.

**No todo el IVA que paga es descontable.** Hay que cumplir los requisitos de los artículos siguientes:
- art. 488: solo el IVA de adquisiciones que sean **costo o gasto** en renta y que se destinen a **operaciones gravadas**;
- art. 491: el IVA de **activos fijos** no otorga descuento, salvo el caso del art. 485-2;
- arts. 494 y 495: no son descontables las compras a proveedores con inscripción cancelada, ficticios o inexistentes;
- art. 496: oportunidad para contabilizarlos.

**Parágrafo del art. 485.** Los saldos a favor por excesos de descontables **por diferencia de tarifa** que no se imputaron en el año o período en que se generaron pueden solicitarse en compensación o devolución, una vez presentada la declaración de renta del período en que se generaron.

**Ejemplo.** Compra de mercancía para revender por $20.000.000: IVA de $3.800.000 (19%), descontable si se cumplen los requisitos.""",
"ET-485", 2026, art="ET arts. 485, 488, 491, 494, 495 y 496", computos=[pct(20000000, 19)])

add("Se me devolvieron compras gravadas. ¿Debo ajustar el IVA descontable?",
"""**Sí.** El art. 486 del ET obliga a ajustar el total de impuestos descontables del período, restándole:

a) el impuesto correspondiente a los **bienes gravados devueltos** por el responsable durante el período;
b) el impuesto correspondiente a **adquisiciones gravadas que se anulen, rescindan o resuelvan** en el período.

**Ejemplo.** Compras con IVA descontable de $7.600.000; devuelve mercancía cuya compra tuvo IVA de $380.000:

1. Descontable inicial: $7.600.000
2. Ajuste por devolución: −$380.000
3. Descontable ajustado: **$7.220.000**

**El parágrafo agrega un caso delicado.** También hay lugar al ajuste en caso de **pérdidas, hurto o castigo de inventario**, **salvo** que el contribuyente demuestre que el bien es de fácil destrucción o pérdida **y** que la pérdida no excede del **3%** del valor de la suma del inventario inicial más las compras.

**Consecuencia.** Si no ajusta, queda con un descontable mayor al que le corresponde.""",
"ET-486", 2026, art="ET arts. 485 y 486", computos=[7600000 - 380000])

add("¿Puedo descontar el IVA de un computador que compré para la oficina?",
"""**No, si lo destina como activo fijo.** El art. 491 del ET: el IVA por la adquisición o importación de **activos fijos no otorgará descuento**, excepto en el caso del art. 485-2.

**La excepción del art. 485-2.** Aplica a contribuyentes cuyo **objeto social y actividad económica principal sea la exploración de hidrocarburos**, que pueden tratar como IVA descontable el pagado en la adquisición e importación de bienes y servicios utilizados en las etapas de exploración y desarrollo.

**Diferencia con un bien para revender.** Si el computador es **inventario** para venderlo, el IVA sí es descontable (art. 485, literal a, con los requisitos del art. 488). Si es activo fijo para su uso, no.

**Advertencia del parágrafo del art. 491:** el beneficio del 485-2 no puede usarse de forma concurrente con el del art. 258-2 del ET.

**Y el art. 493:** el IVA que deba tratarse como descuento **no puede** tomarse como costo o gasto en renta.""",
"ET-491", 2026, art="ET arts. 485-2, 491 y 493")

add("Si no puedo descontar el IVA, ¿puedo tomarlo como gasto en renta?",
"""**Depende.** El art. 493 del ET dice: en ningún caso el IVA que **deba ser tratado como descuento** podrá ser tomado como costo o gasto en el impuesto sobre la renta.

**La lectura inversa** es la que interesa: si el IVA **no** es descontable (por ejemplo, porque la operación no está gravada, o porque se trata de un activo fijo), puede tratarse como mayor valor del costo o gasto, según las reglas de renta.

**El caso del art. 502.** Los responsables del **régimen simplificado** podrán llevar el IVA pagado en la adquisición de bienes y servicios **como costo o gasto** en su declaración de renta, cuando reúna los requisitos para ser tratado como impuesto descontable.

**Regla práctica:**
1. ¿El IVA es descontable? Entonces va al descontable y **no** al costo.
2. ¿No es descontable? Entonces puede ir al costo o gasto, según las normas de renta.

**No se puede** hacer las dos cosas con el mismo IVA: sería doble beneficio.""",
"ET-493", 2026, art="ET arts. 493 y 502")

add("Compré a un proveedor al que le cancelaron la inscripción. ¿Puedo descontar el IVA?",
"""**No.** El art. 494 del ET: a partir de la fecha de publicación de sus nombres en un diario de amplia circulación nacional, **no se podrá efectuar descuento alguno** por adquisiciones realizadas de quienes la Dirección General de Impuestos Nacionales les hubiere **cancelado la inscripción de responsables**.

**La fecha importa.** La restricción corre desde la publicación; las compras anteriores a esa fecha no quedan afectadas por esta regla.

**Además**, la DIAN cancelará de oficio las inscripciones cuando se trate de **proveedores no responsables**.

**Consecuencia práctica.** El IVA facturado por ese proveedor no puede llevarse como descontable; según el art. 493, podría tratarse como mayor costo o gasto, pero no como descuento.

**Cómo protegerse.** Verifique la condición del proveedor en el RUT y en los listados oficiales antes de tomar el IVA como descontable. La carga de la prueba de la procedencia del descuento es del responsable.""",
"ET-494", 2026, art="ET arts. 493 y 494")

add("¿Qué pasa si mi proveedor resulta ficticio?",
"""El IVA de esas compras **no da derecho a descuento**.

El art. 495 del ET: a partir de la fecha de publicación en un diario de amplia circulación nacional, **no darán derecho a impuestos descontables** las compras o gastos efectuados a quien el Administrador de Impuestos respectivo hubiere declarado como:

a) **proveedores ficticios**: personas o entidades que facturan ventas o prestación de servicios **simulados o inexistentes**;
b) los demás casos que el artículo enumera a continuación.

**Qué implica.** El IVA facturado por ese proveedor se cae como descontable, y además la operación queda cuestionada como costo o gasto.

**Diferencia con el art. 494.** El art. 494 se refiere a proveedores con **inscripción cancelada**; el art. 495, a proveedores **ficticios o inexistentes** declarados por la Administración. Ambos producen el mismo efecto sobre el descuento.

**Recomendación.** Conservar prueba de la existencia real de la operación (entrega, pago, soportes) es la mejor defensa.""",
"ET-495", 2026, art="ET arts. 494 y 495")

add("¿Hasta cuándo puedo contabilizar un IVA descontable?",
"""Depende de la periodicidad de la declaración.

**Si declara bimestralmente** (art. 496 del ET): las deducciones e impuestos descontables solo pueden contabilizarse en el período fiscal de su causación **o en uno de los tres períodos bimestrales inmediatamente siguientes**, y solicitarse en la declaración del período en que se contabilizaron.

**Si declara cuatrimestralmente:** en el período de causación **o en el cuatrimestral inmediatamente siguiente**.

**Caso especial del parágrafo, sector construcción:** el IVA descontable solo puede contabilizarse en el período de causación o en cualquiera de los **dos períodos inmediatamente siguientes**, y solicitarse como descontable en el período en que ocurra la **escrituración** de cada unidad inmobiliaria gravada. Además, debe corresponder proporcionalmente a los costos directos e indirectos atribuibles a las unidades gravadas.

**Ejemplo.** IVA causado en el bimestre enero-febrero: puede contabilizarse en ese bimestre o en marzo-abril, mayo-junio o julio-agosto, y pedirse en la declaración del bimestre en que se contabilizó.

**Si se pasa del plazo**, el descuento se pierde.""",
"ET-496", 2026)

add("Soy intermediario y vendí por cuenta de un tercero. ¿Cómo calculo mi descuento de IVA?",
"""El art. 497 del ET lo regula para los intermediarios de los **incisos 1 y 2 del art. 438**.

Deben calcular como descuento imputable al período fiscal en el que se realizó la venta gravada **el importe que resulte de aplicar la tarifa del impuesto sobre el valor neto liquidado al tercero** por concepto de la operación.

**Ejemplo.** Venta por $10.000.000, de los cuales $1.000.000 corresponden al intermediario:

1. Valor neto liquidado al tercero: $9.000.000
2. Tarifa 19% (art. 468, 2026)
3. Descuento imputable: $9.000.000 × 0,19 = **$1.710.000**

**Condición del artículo:** para que proceda el descuento, el tercero debe revestir la condición de **responsable del impuesto** y no encontrarse dentro de las situaciones que el artículo excluye.

**Conexión con el art. 455:** la base del intermediario es el valor total de la venta y la del tercero es ese valor menos la parte del intermediario. El art. 497 usa esa misma lógica para el descuento.""",
"ET-497", 2026, art="ET arts. 438, 455 y 497", computos=[pct(9000000, 19)])

add("Soy del régimen simplificado. ¿Puedo llevar el IVA que pago como costo?",
"""**Sí.** El art. 502 del ET: los responsables del **régimen simplificado** podrán llevar el IVA que hubieren pagado en la **adquisición de bienes y servicios como costo o gasto** en su declaración de renta, **cuando reúna los requisitos para ser tratado como impuesto descontable**.

**La condición es curiosa y hay que leerla con cuidado:** se exige que el IVA cumpla los requisitos para ser descontable, aunque el contribuyente no pueda descontarlo por pertenecer al régimen simplificado. Es decir, la norma le permite recuperarlo por la vía del costo.

**Contraste con el art. 493.** Ese artículo prohíbe tomar como costo el IVA que **deba** tratarse como descuento. El art. 502 es una excepción para quien, por su régimen, no descuenta.

**Ejemplo.** Compra de $5.000.000 con IVA de $950.000 (19%): el régimen simplificado puede llevar esos $950.000 como mayor costo o gasto en renta, si cumple los requisitos.

**Ojo:** la figura del régimen simplificado ha sido objeto de reformas; verifique su vigencia.""",
"ET-502", 2026, art="ET arts. 493 y 502", computos=[pct(5000000, 19)])

_u35 = uvt(3500, 2026)
add("¿Puede la DIAN convertirme en responsable de IVA sin que yo lo pida?",
f"""**Sí.** El art. 508-1 del ET permite a la Administración **reclasificar oficiosamente** a los no responsables en responsables, cuando cuente con información objetiva que evidencie que lo son.

Entre las circunstancias que el artículo menciona: que **formalmente se cambie de establecimiento de comercio pero en la práctica siga funcionando el mismo negocio** y las ventas sean iguales o superen las **3.500 UVT**.

**Cuánto son 3.500 UVT en 2026.** Con la UVT de $52.374:

1. 3.500 × $52.374 = ${money(_u35.raw)}
2. Regla del art. 868: más de $10.000, al múltiplo de mil
3. Umbral: **${_u35.s}**

**Qué busca.** Evitar la fragmentación artificial de negocios para mantenerse por debajo del umbral.

**Consecuencia.** La reclasificación no depende de una solicitud del contribuyente: es una facultad de control de la DIAN, y desde ese momento el negocio entra al régimen de responsables.""",
"ET-508-1", 2026, computos=[_u35])

add("Dejé de cumplir los requisitos para no ser responsable de IVA. ¿Desde cuándo soy responsable?",
f"""Desde el **inicio del período inmediatamente siguiente** a aquel en el cual dejó de cumplir los requisitos.

El art. 508-2 del ET: los no responsables del IVA **pasarán a ser responsables a partir de la iniciación del período inmediatamente siguiente** a aquel en el cual dejen de cumplir los requisitos del **parágrafo 3 del art. 437**.

**La excepción:** salvo lo previsto en el inciso 2 de ese parágrafo, caso en el cual deberán **inscribirse previamente a la celebración del contrato** correspondiente.

**Ejemplo.** Si en el bimestre mayo-junio de 2026 deja de cumplir los requisitos, pasa a ser responsable desde el inicio del bimestre siguiente (julio).

**Para tener en cuenta.** El umbral del art. 508-1 usa **3.500 UVT**, que en 2026 equivalen a **${_u35.s}** (3.500 × $52.374 = ${money(_u35.raw)}, aproximado por el art. 868).

**Consecuencia.** Desde ese momento debe facturar con IVA, declarar y cumplir las obligaciones del régimen.""",
"ET-508-2", 2026, art="ET arts. 437 y 508-2", computos=[_u35, 3500])

add("¿Qué registros contables debo llevar como responsable de IVA?",
"""El art. 509 del ET exige a los responsables del **régimen común**, incluidos los exportadores:

1. un **registro auxiliar de ventas y compras**;
2. una **cuenta mayor o de balance** denominada **"impuesto a las ventas por pagar"**, con estos registros:
   - **en el haber o crédito:** el valor del impuesto generado por las operaciones gravadas y el valor de los impuestos a que haya lugar;
   - **en el debe o débito:** los registros que el artículo detalla a continuación.

**Y el art. 510** agrega una cuenta para los agentes de retención: **"impuesto a las ventas retenido"**, donde se registra la causación y el pago de los valores retenidos.

**Por qué importa.** Estos registros son el soporte de la declaración y de los descontables. Sin ellos, el art. 484 condiciona las deducciones a que estén "debidamente respaldadas en la contabilidad".

**Ojo:** este requisito es del régimen común. El art. 502 se refiere aparte al régimen simplificado.""",
"ET-509", 2026, art="ET arts. 484, 509 y 510")

add("¿Estoy obligado a entregar factura por todas mis ventas?",
"""**Sí.** El art. 511 del ET: los responsables del IVA **deberán entregar factura o documento equivalente por todas las operaciones que realicen**.

**Alcance.** No dice "por las operaciones gravadas": dice **todas**. La obligación es del responsable y cubre el conjunto de sus operaciones.

**Relación con otros artículos:**
- art. 421: los retiros de bienes para uso o para activos fijos se consideran venta, así que también deben soportarse;
- art. 453: si no hay factura o documento equivalente, se presume que el valor de la operación es el **corriente en plaza**;
- art. 511 se complementa con la obligación de discriminar el impuesto cuando la operación está gravada.

**Consecuencia de no facturar.** No es solo una falta formal: el art. 453 permite a la Administración recalcular la base a valor de mercado, y eso suele aumentar el IVA.

**Ojo:** la facturación electrónica tiene reglas propias que no están en este artículo.""",
"ET-511", 2026, art="ET arts. 421, 453 y 511")

add("¿El IVA de las cervezas nacionales se rige por las reglas generales?",
"""**No del todo.** El art. 512 del ET: el IVA aplicable a las **cervezas de producción nacional**, que **se liquida conjuntamente con el impuesto al consumo** de ese producto, **se continúa rigiendo por las normas sobre la materia vigentes con anterioridad al 29 de diciembre de 1983**.

**Qué significa.** Es una norma de remisión: para las cervezas nacionales no se aplica sin más el régimen general, sino las reglas anteriores a esa fecha, en lo que respecta a la liquidación conjunta con el impuesto al consumo.

**Y la base tiene su propia regla.** El art. 475 del ET: la base del IVA de cervezas, sifones y refajos está constituida por el **precio de venta menos el impuesto al consumo**.

**Ejemplo.** Precio de venta $3.000 e impuesto al consumo $800:

1. Base: $3.000 − $800 = $2.200
2. IVA al 19% (art. 468, 2026): **$418**

**Cuidado:** este artículo se refiere a cervezas de **producción nacional**.""",
"ET-512", 2026, art="ET arts. 468, 475 y 512", computos=[pct(2200, 19), 2200, 800])

add("¿El IVA de un activo fijo comprado puede descontarse algún día?",
"""**Como regla, no.** El art. 491 del ET: el IVA por adquisición o importación de **activos fijos no otorga descuento**, excepto el caso del art. 485-2.

**La única excepción del 485-2:** contribuyentes cuyo **objeto social y actividad económica principal sea la exploración de hidrocarburos**, que pueden presentar declaración de IVA desde el inicio de la actividad exploratoria y tratar como descontable el IVA pagado en bienes y servicios utilizados en exploración y desarrollo.

**Qué pasa entonces con ese IVA.** No se descuenta, pero puede formar parte del costo del activo o del gasto, según las reglas de renta (el art. 493 prohíbe llevarlo a costo solo cuando **debe** tratarse como descuento).

**Alternativa en renta.** Existe la posibilidad de usar el beneficio del art. 258-2, pero el parágrafo del art. 491 prohíbe **usarlo de forma concurrente** con el del 485-2.

**Ejemplo.** Compra de maquinaria por $50.000.000 con IVA de $9.500.000: ese IVA no es descontable; se capitaliza como mayor valor del activo.""",
"ET-491", 2026, art="ET arts. 485-2, 491 y 493", computos=[pct(50000000, 19)])

add("¿La devolución bimestral de IVA aplica a todos los bienes exentos?",
"""**No.** El art. 489 del ET regula el descuento y la devolución bimestral **en las operaciones del art. 481**, y precisa que solo hay lugar a ella cuando quien efectúa la operación es un **responsable del IVA** según lo establecido en ese artículo.

**Es decir, hay dos filtros:**
1. que la operación esté en la lista taxativa del art. 481 (exportaciones, ventas a comercializadoras internacionales, servicios utilizados exclusivamente en el exterior, servicios turísticos a residentes en el exterior);
2. que quien la realiza sea responsable del IVA.

**El artículo agrega una regla de proporción:** cuando el responsable tenga saldo a favor en el bimestre y en ese período haya generado **ingresos gravados y de los que trata el art. 481**, la devolución se limita conforme a la proporción que el artículo establece.

**Ejemplo.** Si en el bimestre solo tuvo ingresos del art. 481, el saldo a favor es devolvible; si mezcló ingresos gravados al 19% con exportaciones, debe prorratear.

**Conclusión.** Ser exento (art. 477) no basta para devolución bimestral: hace falta estar en el art. 481 y ser responsable.""",
"ET-489", 2026, art="ET arts. 481 y 489")

add("Compro insumos que uso para ventas gravadas y para exportaciones. ¿Cómo imputo el IVA descontable?",
"""**Proporcionalmente.**

El art. 490 del ET: cuando los bienes y servicios que otorgan derecho a descuento se destinan **indistintamente a operaciones gravadas, exentas o excluidas** y no es posible establecer su imputación directa, el cómputo del descuento se hace **en proporción al monto de tales operaciones del período fiscal** correspondiente.

**Y una regla de cierre:** la **inexistencia de operaciones** determina la **postergación** del cómputo al período fiscal siguiente en el que se verifique alguna de ellas.

**Ejemplo.** IVA descontable común de $1.000.000. En el período: ventas gravadas $60.000.000 y exportaciones $40.000.000 (total $100.000.000):

1. Proporción de operaciones que dan derecho: 60% (solo las gravadas) o 100% según el tratamiento de las exentas
2. Si se prorratea solo por gravadas: $1.000.000 × 60% = **$600.000** imputables

**Ojo:** la proporción exacta depende de si la operación es gravada, exenta o excluida, porque cada una tiene efecto distinto sobre el derecho a descuento.""",
"ET-490", 2026, computos=[pct(1000000, 60)])

add("¿Puedo descontar el IVA de una compra que no tiene relación con mi actividad?",
"""**Como regla, no.** El art. 488 del ET limita el descuento: solo otorga derecho el IVA por adquisiciones de bienes corporales muebles y servicios, y por importaciones, que **de acuerdo con las normas del impuesto a la renta resulten computables como costo o gasto de la empresa** y que **se destinen a operaciones gravadas** con IVA.

**Dos condiciones acumulativas:**
1. que la adquisición sea costo o gasto en renta;
2. que se destine a operaciones gravadas.

**Ejemplo.** Compra de $10.000.000 con IVA de $1.900.000 destinada a un servicio **excluido**: el IVA no es descontable, porque la operación no es gravada.

**La excepción del art. 336, numeral 5 (renta).** Esa deducción del 1% de adquisiciones no exige relación de causalidad con la actividad productora de renta, pero el propio numeral 5.1 excluye que la adquisición se haya pedido como **impuesto descontable en IVA**. Son beneficios distintos y no se acumulan.

**Consecuencia.** No todo IVA pagado es recuperable: hay que rastrear el destino de la compra.""",
"ET-488", 2026, art="ET arts. 336, 485 y 488", computos=[pct(10000000, 19)])

add("Cancelé un contrato de seguro por mora. ¿Puedo descontar el IVA ya pagado?",
"""**Sí, en la parte que corresponda.**

El art. 487 del ET: en los casos de **terminación del contrato por mora en el pago de la prima**, hay lugar al descuento de los impuestos pagados en períodos anteriores que correspondan a **la parte de la prima no pagada**.

Y en los casos de **revocación unilateral** del contrato, hay lugar al descuento de los impuestos pagados que correspondan a **la parte no devengada** de la prima.

**Ejemplo.** Póliza con prima anual de $12.000.000 e IVA de $2.280.000. Si a los seis meses se termina por mora y la prima no pagada es de $6.000.000:

1. IVA de la parte no pagada: $6.000.000 × 19% = **$1.140.000**
2. Ese valor puede descontarse

**Fíjese en la diferencia entre los dos supuestos:** por mora se toma la parte **no pagada**; por revocación unilateral, la parte **no devengada**. No son lo mismo y pueden dar cifras distintas.""",
"ET-487", 2026, computos=[pct(12000000, 19), pct(6000000, 19)])
