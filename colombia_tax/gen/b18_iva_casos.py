# -*- coding: utf-8 -*-
"""Lote 18: IVA - casos y angulos nuevos (35 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Sobre qué base se liquida el IVA del servicio telefónico?",
"""Sobre la **base general del art. 447**: el valor total de la operación.

El art. 462 del ET lo dice en una frase: "La base gravable en el servicio telefónico es la **general**, contemplada en el **artículo 447** del Estatuto Tributario."

**Qué significa.** No hay base especial para telefonía: se aplica el valor total de la operación, con los conceptos del art. 447 (gastos de financiación, accesorios, seguros, comisiones, garantías y demás erogaciones complementarias).

**Ejemplo.** Factura mensual de $120.000:

1. Base: $120.000
2. Si el servicio está gravado, IVA al 19% (art. 468, 2026) = **$22.800**
3. Total: $142.800

**Ojo con la exclusión parcial.** El numeral 8 del art. 476 excluye, en el **servicio telefónico local**, los **primeros 325 minutos mensuales** facturados a usuarios de **estratos 1, 2 y 3**, y el servicio prestado desde **teléfonos públicos**. Esa exclusión es sobre los minutos, no sobre la base.

**Y con la causación:** el art. 432 la fija en el **momento del pago**, no en la factura.""",
"ET-462", 2026, art="ET arts. 432, 447, 462 y 476",
computos=[120000, pct(120000, 19), 325, 142800])

add("Vendí un carro a un tercero que lo revende por mí. ¿Cambia la base del IVA?",
"""**No necesariamente, pero hay una regla que lo afecta.**

**La regla general del art. 455:** en las ventas por cuenta de terceros de los incisos 1 y 2 del art. 438, la base para el **intermediario** es el **valor total de la venta**; para el **tercero** por cuya cuenta se vende, ese mismo valor **disminuido en la parte que le corresponda al intermediario**.

**Pero si es un activo fijo vendido habitualmente por cuenta y a nombre de terceros**, aplica el art. 456: la base es **la parte del valor que le corresponda al intermediario, más la comisión, honorarios y demás emolumentos**.

**Ejemplo.** Carro vendido en $70.000.000 con comisión de $4.000.000:

- **Art. 455 (venta por cuenta de tercero a nombre propio):** base del intermediario = $70.000.000; base del tercero = $66.000.000
- **Art. 456 (activo fijo por cuenta y a nombre de terceros):** base = $4.000.000 (la comisión), con piso del **3% del precio** (art. 457) = $2.100.000

**Ojo con el piso.** En el caso del art. 456, la base no puede ser inferior al **3% del precio de venta**, o al **5%** si es automotor con un año o menos de salida de fábrica o de nacionalización.

**Y con la calificación.** La diferencia entre aplicar el art. 455 o el art. 456 puede ser enorme: $70.000.000 frente a $4.000.000 de base.""",
"ET-455", 2026, art="ET arts. 438, 455, 456 y 457",
computos=[70000000, 4000000, pct(70000000, 3), 66000000])

add("¿Qué pasa con el IVA si vendo un negocio en marcha entre empresas vinculadas por un tercero?",
"""La **vinculación económica subsiste**, y eso afecta la base.

El art. 452 del ET: "La vinculación económica **subsiste**, cuando la enajenación se produce entre vinculados económicamente **por medio de terceros no vinculados**."

**Qué significa.** No se puede romper la vinculación interponiendo una persona ajena a la operación. Si A y B son vinculadas y venden a través de C (no vinculada), A y B siguen siendo vinculadas para efectos tributarios.

**Por qué importa en IVA.** De la vinculación dependen:
- la **base gravable** por financiación del vinculado (arts. 449 y 449-1);
- el ajuste por **subfacturación** cuando el valor es inferior al corriente en plaza (art. 453);
- el piso del **valor comercial** (art. 463).

**Ejemplo.** Venta de un local entre dos empresas del mismo grupo, con un tercero como intermediario formal, por $200.000.000 cuando el valor comercial es $280.000.000:

1. La vinculación subsiste (art. 452)
2. La base se ajusta al corriente en plaza (art. 453)
3. IVA al 19% sobre **$280.000.000** = $53.200.000, en lugar de $38.000.000

**Ojo:** el art. 450 define los casos de vinculación y el art. 451 cuándo una sociedad es subordinada.""",
"ET-452", 2026, art="ET arts. 450, 451, 452, 453 y 463",
computos=[200000000, 280000000, pct(280000000, 19), pct(200000000, 19)])

add("¿Los créditos incobrables dan derecho a descontar el IVA?",
"""**No, en ningún caso.**

El art. 492 del ET: "Los créditos y deudas incobrables **en ningún caso** darán derecho a descuento."

**Qué significa.** Si usted vendió a crédito, facturó con IVA y el cliente no paga, **no puede recuperar el IVA** por esa vía.

**Ejemplo.** Venta a crédito de $50.000.000 con IVA de $9.500.000, que el cliente nunca paga:

1. El IVA se causó con la factura (art. 429)
2. El cliente no paga
3. **No hay descuento** por incobrabilidad (art. 492)
4. El IVA se pierde como crédito

**Qué sí existe.** El art. 484 permite deducir el IVA de operaciones **anuladas, rescindidas o resueltas**, y de **devoluciones**. Pero eso exige que la operación se deshaga, no solo que no se pague.

**Ojo con la diferencia:** una venta **resuelta** (por ejemplo, por incumplimiento con resolución del contrato) sí genera deducción (art. 484). Una venta **impaga** no.

**Y con renta:** la pérdida por incobrabilidad puede tener tratamiento en renta, en normas que no están en la fuente consultada.""",
"ET-492", 2026, art="ET arts. 429, 484 y 492",
computos=[50000000, pct(50000000, 19)])

add("¿Cómo se liquida el IVA de una transferencia temporal de valores?",
"""Los ingresos tienen **la misma naturaleza y tratamiento fiscal del título transferido**.

El art. 486-2 del ET: "Los ingresos y rendimientos de las **transferencias temporales de valores** deberán tener la **misma naturaleza y tratamiento fiscal del título transferido**."

**Qué significa.** La transferencia temporal no crea una figura tributaria nueva: se mira el título subyacente y se le aplica su tratamiento.

**Ejemplo.** Transferencia temporal de un título de deuda pública:

1. Se identifica el tratamiento del título transferido
2. Los rendimientos de la transferencia siguen ese mismo tratamiento
3. No se recalifican como un negocio distinto

**Por qué importa.** Evita que la transferencia temporal se use para convertir un rendimiento gravado en uno no gravado, o al revés.

**Ojo:** el artículo es una norma de **calificación**, no de tarifa. La tarifa sale del título subyacente.

**Y con el art. 397:** en títulos con descuento, el rendimiento y la retención se causan en la enajenación. Esa regla se conecta con esta.

**Advertencia:** el texto del art. 486-2 en la fuente consultada es muy breve; puede tener incisos adicionales que no llegaron.""",
"ET-486-2", 2026, art="ET arts. 397 y 486-2")

add("¿Las cervezas tienen tarifa diferencial del 20% o del 35%?",
"""**El texto consultado no lo dice.**

El art. 473 del ET tiene como título "**TARIFAS ESPECIALES PARA PRODUCTOS DERIVADOS DEL PETROLEO Y CERVEZAS**", pero en la fuente consultada **el artículo solo trae el título**: 67 caracteres, sin el contenido.

**Por eso no puedo afirmar la tarifa.** Lo que sí está en el material:
- el **art. 475** fija la **base gravable** de cervezas, sifones y refajos: el **precio de venta menos el impuesto al consumo**;
- el **art. 512** dispone que el IVA de las cervezas de **producción nacional** se sigue rigiendo por las normas anteriores al 29 de diciembre de 1983, y se liquida conjuntamente con el impuesto al consumo;
- el **art. 468** fija la tarifa general del **19%**.

**Ejemplo de la base** (que sí está en la fuente). Precio de venta $3.000 e impuesto al consumo $800:

1. Base: $3.000 − $800 = **$2.200**
2. Con la tarifa general del 19%: $418

**Ojo:** si aplicara una tarifa diferencial del art. 473, el resultado cambiaría. Pero ese dato **no está en el texto entregado**, así que no lo voy a suponer.

**Recomendación:** consulte la versión oficial del art. 473 antes de liquidar.""",
"ET-473", 2026, art="ET arts. 468, 473, 475 y 512",
computos=[3000, 800, 2200, pct(2200, 19)])

add("¿El gas propano para uso doméstico está excluido del IVA?",
"""El **título del artículo lo sugiere**, pero el **texto no lo desarrolla**.

El registro del art. 424-6 en la fuente consultada tiene 65 caracteres y su contenido es: "ARTICULO 424-7. OTROS BIENES EXCLUIDOS DEL IMPUESTO A LAS VENTAS." Es decir, **el título del artículo siguiente**, no la lista.

**Qué puedo decirle con certeza:**
- el art. 424 del ET contiene la lista de bienes **excluidos**, identificados por nomenclatura arancelaria;
- el art. 424-6 aparece en la fuente como un artículo sobre "otros bienes excluidos", pero **sin el listado**;
- si el gas propano estuviera en esa lista, su venta **no causaría** IVA.

**Qué no puedo decirle:** que el gas propano esté excluido, porque la lista no está en el material.

**Ejemplo de cómo se verifica.** Se busca la subpartida arancelaria del gas propano en la lista del art. 424 y en la del art. 424-6 (o la norma que corresponda). Sin la lista, no hay respuesta.

**Ojo:** este es uno de los casos donde el material entregado está incompleto. Es mejor decirlo que inventar la exclusión.""",
"ET-424-6", 2026, art="ET arts. 424 y 424-6")

add("¿La vinculación económica afecta la base del IVA cuando vendo a través de un tercero?",
"""**Sí, si el tercero no rompe la vinculación.**

El art. 452 del ET: la vinculación económica **subsiste** cuando la enajenación se produce entre vinculados **por medio de terceros no vinculados**.

**Y el art. 450** define los casos de vinculación: matriz y subordinada, dos subordinadas de la misma matriz, o capital común del **50% o más** en la misma persona.

**Ejemplo.** Empresa A vende a empresa B (ambas del mismo dueño) usando a C como intermediario:

1. A y B siguen vinculadas (art. 452)
2. La base se ajusta al **corriente en plaza** si el precio es inferior (art. 453)
3. Y la financiación de un vinculado entra en la base, salvo entidad vigilada (arts. 449 y 449-1)

**Ejemplo numérico.** Venta por $100.000.000 con valor de mercado de $150.000.000:

1. Base declarada: $100.000.000
2. Base ajustada: **$150.000.000**
3. IVA al 19%: $28.500.000 en lugar de $19.000.000

**Ojo con la carga de la prueba.** El art. 453 admite prueba en contrario, pero es el contribuyente quien debe aportarla.""",
"ET-452", 2026, art="ET arts. 449, 449-1, 450, 452 y 453",
computos=[100000000, 150000000, pct(150000000, 19), pct(100000000, 19)])

add("Vendí un lote por $150.000.000 y el comprador es una empresa. ¿Quién paga el IVA?",
"""**Depende de si la venta causa IVA**, y el pago de la retención es un trámite aparte.

**¿Causa IVA?** El parágrafo 1 del art. 420 del ET excluye las ventas de **activos fijos**, salvo las excepciones para inmuebles de uso residencial, automotores vendidos habitualmente por cuenta de terceros, y aerodinos. Un lote que usted usó como activo fijo, en principio, **no causa IVA**.

**La retención de renta sí aplica:** el art. 398 fija el **1%** sobre la enajenación de activos fijos de personas naturales.

1. Retención: $150.000.000 × 1% = **$1.500.000**

**Y si el comprador es persona jurídica**, el parágrafo del art. 401 exige que pague la retención con **recibo oficial** y que el **notario verifique** el pago como requisito previo a la escritura.

**Ojo con la ambigüedad del parágrafo 1 del art. 420.** La mención de "inmuebles de uso residencial" entre las excepciones genera dudas sobre si cubre toda venta de vivienda o solo la habitual por cuenta de terceros. Es una **interpretación**, no una frase literal. Para un lote no residencial, la lectura de exclusión es más sólida.

**Y con el art. 463:** si hubiera IVA, la base no podría ser inferior al valor comercial.""",
"ET-420", 2026, art="ET arts. 398, 401, 420 y 463",
computos=[150000000, pct(150000000, 1)])

add("Importé un bien que también se fabrica en Colombia. ¿Puedo aplicar la exclusión del art. 428?",
"""**En principio no.** El art. 482-1 del ET limita esa posibilidad.

El texto: no podrá aplicarse **exención ni exclusión del IVA** en las importaciones de bienes **cuando tengan producción nacional y se encuentren gravados** con el impuesto sobre las ventas.

**Qué busca.** Evitar que se importe libre de IVA un bien que la industria nacional produce y que, vendido aquí, sí paga el impuesto.

**Ejemplo.** Importación de un bien excluido por el art. 428, pero que se fabrica en Colombia y está gravado:

1. La exclusión del art. 428 no se puede aplicar
2. El IVA se causa en la importación
3. Base: la aduanera más los derechos (art. 459)

**La certificación.** Cuando se requiera acreditar la **no existencia de producción nacional**, el art. 482-1 exige que la expida el **Incomex**.

**Ojo con el parágrafo.** El propio artículo exceptúa algunos casos de esa limitación; hay que revisarlo para el bien concreto.

**Y con el literal e) del art. 428:** la importación temporal de maquinaria pesada exige justamente que **no se produzca en el país**. Es la misma lógica.""",
"ET-482-1", 2026, art="ET arts. 428, 459 y 482-1")

add("¿Qué pasa con el IVA si una sociedad se escinde?",
"""Se aplican las reglas de renta de los arts. 319, 319-3 y 319-5, por remisión.

El art. 428-2 del ET: "Lo dispuesto en los **artículos 319, 319-3 y 319-5** de este Estatuto, es igualmente válido en materia del **impuesto sobre las ventas**."

**Qué significa.** La escisión (y la fusión) tienen, para el IVA, el mismo tratamiento que les da el régimen de renta en esos artículos. No hay reglas propias de IVA: se trasladan las de renta.

**Ejemplo.** Sociedad escindida con saldo a favor de IVA:

1. El tratamiento de ese saldo en la sociedad resultante se determina por remisión
2. No hay una regla autónoma de IVA para el caso

**Advertencia honesta:** el contenido de los arts. 319, 319-3 y 319-5 **no forma parte de la fuente consultada**. Aquí se explica la remisión, no el detalle.

**Ojo con la consecuencia práctica.** Si en una fusión o escisión hay transferencia de bienes, la pregunta clave es si eso constituye venta para IVA. La respuesta está en esos artículos, no en el art. 428-2.

**Recomendación:** para una operación de reorganización, revise los tres artículos en la versión oficial antes de facturar.""",
"ET-428-2", 2026, art="ET arts. 319, 319-3, 319-5 y 428-2")

add("Compré un camión para mi empresa transportadora. ¿Puedo descontar el IVA?",
"""**Como regla, no**, porque es un activo fijo.

El art. 491 del ET: el IVA por adquisición o importación de **activos fijos no otorgará descuento**, excepto en el caso del art. 485-2.

**La excepción del art. 485-2** es para contribuyentes cuyo objeto social y actividad económica principal sea la **exploración de hidrocarburos**. Una empresa transportadora no califica.

**Ejemplo.** Camión de $400.000.000 con IVA de $76.000.000:

1. El IVA **no es descontable**
2. Se capitaliza como mayor valor del activo
3. Se deprecia junto con el camión

**Compare con un bien para revender.** Si usted fuera concesionario y el camión fuera **inventario**, el IVA sí sería descontable (art. 485, literal a, con los requisitos del art. 488).

**Ojo con el art. 493.** El IVA que **debe** tratarse como descuento no puede llevarse a costo. Pero el IVA de un activo fijo, que **no** es descontable, sí puede formar parte del costo del activo.

**Y con el art. 258-2:** existe un beneficio alternativo en renta, pero el parágrafo del art. 491 prohíbe usarlo **concurrentemente** con el del art. 485-2.""",
"ET-491", 2026, art="ET arts. 485, 485-2, 491 y 493",
computos=[400000000, pct(400000000, 19)])

add("¿Qué IVA puedo descontar de un carro que compré para el servicio de taxi?",
"""**Depende de si es activo fijo o inventario, y de si el servicio está gravado.**

**Si es activo fijo de su empresa de taxi:** el art. 491 del ET no permite descontar el IVA de activos fijos, salvo el art. 485-2 (hidrocarburos).

**Si es inventario** (usted los compra para vender): sí es descontable (art. 485, literal a).

**Y hay un requisito adicional del art. 488:** solo otorga derecho a descuento el IVA de adquisiciones que sean **costo o gasto** en renta y que se **destinen a operaciones gravadas**.

**Ejemplo.** Carro de $80.000.000 con IVA de $15.200.000, usado como activo fijo en una empresa de transporte:

1. No es descontable (art. 491)
2. Se capitaliza: costo del activo $95.200.000
3. Se deprecia con el vehículo

**Ojo con el servicio de transporte.** El numeral 9 del art. 476 excluye el **transporte público terrestre de personas**. Si el servicio está excluido, tampoco habría operaciones gravadas a las que imputar el IVA.

**Y con el art. 490:** si tuviera operaciones gravadas y excluidas mezcladas, el IVA común se imputa proporcionalmente.""",
"ET-491", 2026, art="ET arts. 476, 485, 488, 490 y 491",
computos=[80000000, pct(80000000, 19), 95200000])

add("¿El IVA que pagué en un servicio se puede descontar si el servicio fue para la administración?",
"""**Sí, si cumple los requisitos del art. 488.**

El art. 485, literal a), permite descontar el IVA **facturado al responsable por la adquisición de bienes corporales muebles y servicios**.

**Pero el art. 488 lo condiciona:** solo otorga derecho a descuento el IVA de adquisiciones que, según las normas de renta, resulten **computables como costo o gasto** de la empresa, y que se **destinen a operaciones gravadas**.

**Ejemplo.** Servicio de contabilidad por $10.000.000 con IVA de $1.900.000, para una empresa que solo vende bienes gravados:

1. Es gasto en renta ✓
2. Se destina a operaciones gravadas ✓
3. IVA descontable: **$1.900.000**

**Y si la empresa solo vende bienes excluidos:**

1. El gasto sigue siendo deducible en renta
2. Pero **no** se destina a operaciones gravadas
3. El IVA **no es descontable**

**Ojo con el art. 490:** si la empresa tiene operaciones gravadas y excluidas mezcladas, el IVA de gastos comunes se imputa **proporcionalmente**.

**Y con el art. 496:** hay plazos para contabilizar el descontable (bimestral: el período y los tres siguientes).""",
"ET-485", 2026, art="ET arts. 485, 488, 490 y 496",
computos=[10000000, pct(10000000, 19)])

add("Vendo bienes gravados y exentos. ¿Cómo reparto el IVA de mis compras?",
"""**Proporcionalmente al monto de las operaciones** del período.

El art. 490 del ET: cuando los bienes y servicios que otorgan derecho a descuento se destinan **indistintamente** a operaciones gravadas, exentas o excluidas, y no es posible establecer su imputación directa, el cómputo del descuento se efectúa **en proporción al monto de tales operaciones** del período fiscal.

**Y agrega:** la **inexistencia de operaciones** determina la **postergación** del cómputo al período siguiente en el que se verifique alguna.

**Ejemplo.** IVA descontable común de $2.000.000. En el bimestre:

- ventas gravadas: $120.000.000
- ventas exentas: $80.000.000
- total: $200.000.000

1. Proporción de gravadas: 60%
2. IVA imputable: $2.000.000 × 60% = **$1.200.000**

**Ojo con la precisión.** La proporción depende de si la operación es **gravada, exenta o excluida**, porque cada una tiene efecto distinto sobre el derecho a descuento. Las excluidas no dan derecho; las exentas, en algunos casos sí (arts. 481 y 489).

**Y con la postergación.** Si en el período no hubo operaciones, el cómputo se posterga; no se pierde.""",
"ET-490", 2026, art="ET arts. 481, 489 y 490",
computos=[2000000, 120000000, 80000000, 200000000, pct(2000000, 60)])

add("¿Puedo descontar el IVA de una compra que hice el año pasado?",
"""**Depende de la periodicidad de su declaración y del plazo del art. 496.**

**Si declara bimestralmente:** las deducciones e impuestos descontables solo pueden contabilizarse en el período de su causación **o en uno de los tres períodos bimestrales inmediatamente siguientes**, y solicitarse en la declaración del período en que se contabilizaron.

**Si declara cuatrimestralmente:** en el período de causación **o en el cuatrimestral inmediatamente siguiente**.

**Ejemplo.** IVA causado en el bimestre enero-febrero de 2026:

1. Puede contabilizarse en ese bimestre, o en marzo-abril, mayo-junio o julio-agosto
2. Se solicita en la declaración del bimestre en que se contabilizó
3. Si se pasa de julio-agosto, **se pierde**

**El caso especial del parágrafo, sector construcción:** el IVA descontable puede contabilizarse en el período de causación o en los **dos inmediatamente siguientes**, y solicitarse en el período en que ocurra la **escrituración** de cada unidad gravada.

**Ojo con la diferencia entre "causación" y "contabilización".** El plazo corre desde la causación, pero el descuento se pide en el período en que se contabilizó.

**Y con la compra del año pasado:** si ya pasaron más de tres bimestres, el descuento se perdió.""",
"ET-496", 2026)

add("¿El IVA de una compra a un proveedor que resultó ficticio se puede descontar?",
"""**No.** El art. 495 del ET lo prohíbe expresamente.

El texto: a partir de la fecha de publicación en un diario de amplia circulación nacional, **no darán derecho a impuestos descontables** las compras o gastos efectuados a quien el Administrador de Impuestos respectivo hubiere declarado como:
- **proveedores ficticios**: personas o entidades que facturen ventas o prestación de servicios **simulados o inexistentes**;
- los demás casos que el artículo enumera.

**Ejemplo.** Compra de $30.000.000 con IVA de $5.700.000 a un proveedor declarado ficticio:

1. El IVA **no es descontable**
2. El gasto también queda cuestionado en renta
3. Aplica desde la **publicación** del nombre

**Diferencia con el art. 494.** Ese se refiere a proveedores con **inscripción cancelada**; el art. 495, a proveedores **ficticios o inexistentes**. Ambos producen el mismo efecto sobre el descuento.

**Ojo con la defensa.** La mejor protección es acreditar la **existencia real** de la operación: entrega, pago, soportes y trazabilidad.

**Y con el art. 493:** si el IVA no es descontable, puede tratarse como mayor costo o gasto, según las reglas de renta.""",
"ET-495", 2026, art="ET arts. 493, 494 y 495",
computos=[30000000, pct(30000000, 19)])

add("¿Qué pasa si me devuelven mercancía después de haber descontado el IVA?",
"""Debe **ajustar el descontable** del período.

El art. 486 del ET: el total de impuestos descontables del período se ajusta **restando**:
- a) el impuesto correspondiente a los **bienes gravados devueltos** por el responsable durante el período;
- b) el impuesto correspondiente a **adquisiciones gravadas que se anulen, rescindan o resuelvan** en el período.

**Ejemplo.** Compras con IVA descontable de $9.500.000; devuelve mercancía cuya compra tuvo IVA de $950.000:

1. Descontable inicial: $9.500.000
2. Ajuste: −$950.000
3. Descontable ajustado: **$8.550.000**

**Y el parágrafo tiene un caso delicado:** también hay lugar al ajuste en **pérdidas, hurto o castigo de inventario**, **salvo** que se demuestre que el bien es de **fácil destrucción o pérdida** y que la pérdida **no excede del 3%** del valor de la suma del inventario inicial más las compras.

**Ejemplo del 3%.** Inventario inicial $50.000.000 y compras $150.000.000:

1. Suma: $200.000.000
2. 3% = **$6.000.000**
3. Pérdida de $4.000.000 en bienes de fácil destrucción: **sin ajuste**
4. Pérdida de $10.000.000: **con ajuste**

**Ojo:** no ajustar deja un descontable mayor al que corresponde.""",
"ET-486", 2026, art="ET arts. 485 y 486",
computos=[9500000, 950000, 8550000, 50000000, 150000000, 200000000,
          pct(200000000, 3), 4000000, 10000000])

add("¿La retención de IVA que me practicaron se imputa en el mismo período?",
"""En el período de la retención **o en cualquiera de los dos siguientes**.

El art. 484-1 del ET: los responsables sujetos a la retención del art. 437-1 podrán llevar el monto retenido como **menor valor del saldo a pagar o mayor valor del saldo a favor**, en la declaración del período **durante el cual se efectuó la retención**, o en la correspondiente a **cualquiera de los dos períodos fiscales inmediatamente siguientes**.

**Ejemplo.** Retención practicada en el bimestre marzo-abril de 2026:

1. Se imputa en marzo-abril, o
2. en mayo-junio, o
3. en julio-agosto
4. Después de eso, se pierde

**Cálculo.** IVA generado $8.000.000, descontable $2.000.000, retención $900.000:

1. Saldo antes de retención: $6.000.000
2. Menos retención: **$5.100.000 a pagar**

**Ojo con la diferencia frente a renta.** En renta, la retención se imputa en el año en que se practicó (art. 373), sin plazo adicional. En IVA sí hay dos períodos de margen.

**Y con el soporte:** necesita el certificado del agente para acreditarla.""",
"ET-484-1", 2026, art="ET arts. 437-1 y 484-1",
computos=[8000000, 2000000, 900000, 6000000, 5100000])

add("¿Puedo solicitar devolución del saldo a favor de IVA por diferencia de tarifa?",
"""**Sí, con una condición: presentar primero la declaración de renta.**

El parágrafo del art. 485 del ET: los saldos a favor en IVA provenientes de **excesos de impuestos descontables por diferencia de tarifa**, que no hayan sido imputados en el IVA durante el año o período en que se generaron, se pueden solicitar en **compensación o devolución** una vez se cumpla con la obligación formal de presentar la **declaración de renta** del período gravable en el cual se generaron los excesos.

**Y precisa:** la solicitud solo puede presentarse **una vez presentada** la declaración de renta.

**Ejemplo.** Empresa que compra al 19% y vende al 5%:

1. IVA descontable: mayor que el generado
2. Saldo a favor por **diferencia de tarifa**
3. No lo imputó en el período
4. Debe presentar la declaración de renta del período
5. Solo entonces puede solicitar compensación o devolución

**Ojo con la secuencia.** La declaración de renta es un **requisito previo**, no un trámite paralelo.

**Y con el art. 489:** para la devolución **bimestral** de las operaciones del art. 481 hay reglas distintas, que exigen ser responsable de IVA y prorratear si hay ingresos gravados mezclados.""",
"ET-485", 2026, art="ET arts. 481, 485 y 489")

add("¿Qué pasa si vendo un bien exento y quiero descontar el IVA de mis compras?",
"""**Depende de si la operación está en el art. 481.**

**La regla general.** El art. 488 exige que la adquisición se destine a **operaciones gravadas**. Una venta **exenta** (tarifa 0%) no es, en estricto sentido, una operación gravada al 19%.

**La excepción del art. 481.** Ese artículo enumera los bienes y servicios exentos **con derecho a devolución bimestral**:
a) bienes que se exporten;
b) ventas a comercializadoras internacionales y servicios intermedios de la producción;
c) servicios prestados en el país y utilizados exclusivamente en el exterior;
d) servicios turísticos a residentes en el exterior.

**Y el art. 489** precisa que solo hay lugar a esa devolución cuando quien efectúa la operación es **responsable del IVA** según el art. 481.

**Ejemplo.** Exportador con IVA descontable de $5.000.000 en el bimestre:

1. Sus exportaciones están en el art. 481, literal a)
2. Es responsable de IVA
3. Puede solicitar devolución del saldo a favor

**Contraste.** Un comerciante que solo vende **bienes exentos del art. 477** (por ejemplo, carne) no tiene devolución bimestral, porque su operación no está en el art. 481. Y el art. 439 dice que esos comerciantes **no son responsables** por esas ventas.

**Ojo:** "exento" no equivale a "con derecho a devolución". Hace falta estar en el art. 481.""",
"ET-488", 2026, art="ET arts. 439, 477, 481, 488 y 489")

add("¿El IVA de un servicio financiero se liquida sobre el valor de la operación?",
"""Sobre las **comisiones y remuneraciones**, no sobre el capital.

El art. 486-1 del ET: en servicios financieros, el impuesto se determina aplicando la tarifa a la base gravable, integrada en cada operación por el **valor total de las comisiones y demás remuneraciones** que perciba el responsable por los servicios prestados, **independientemente de su denominación**.

**Ejemplo.** Un banco cobra una comisión de $600.000 por una operación:

1. Base: $600.000
2. IVA al 19% (art. 468, 2026): **$114.000**

**Lo que NO es base:** el monto del crédito, el capital, los intereses. El artículo habla de **comisiones y remuneraciones**.

**Dos exclusiones del mismo artículo:**
- no aplica a los servicios de los **numerales 2, 16 y 23 del art. 476**;
- no aplica al **servicio de seguros**, que se rige por disposiciones especiales.

**Quién responde.** El art. 443-1: establecimientos bancarios, corporaciones financieras, compañías de financiamiento comercial, almacenes generales de depósito y demás entidades vigiladas, con excepción de las administradoras de fondos de pensiones y cesantías.

**Ojo:** la base es la **remuneración**, no el volumen de la operación financiera.""",
"ET-486-1", 2026, art="ET arts. 443-1, 468, 476 y 486-1",
computos=[600000, pct(600000, 19)])

add("¿Qué pasa con el IVA descontable si el seguro se termina por mora?",
"""Hay lugar al **descuento de los impuestos pagados** en la parte correspondiente.

El art. 487 del ET:
- en los casos de **terminación del contrato por mora en el pago de la prima**, hay lugar al descuento de los impuestos pagados en períodos anteriores que correspondan a la **parte de la prima no pagada**;
- en los casos de **revocación unilateral** del contrato, hay lugar al descuento de los impuestos pagados que correspondan a la **parte no devengada** de la prima.

**Ejemplo.** Póliza con prima anual de $24.000.000 e IVA de $4.560.000. Terminación por mora a los seis meses, con prima no pagada de $12.000.000:

1. IVA de la parte no pagada: $12.000.000 × 19% = **$2.280.000**
2. Ese valor puede descontarse

**Fíjese en la diferencia entre los dos supuestos:**
- **mora:** parte **no pagada**;
- **revocación unilateral:** parte **no devengada**.

Pueden dar cifras distintas, porque la prima no pagada y la no devengada no coinciden necesariamente.

**Ojo:** el artículo habla de "impuestos pagados en períodos anteriores", así que opera como ajuste de descontables.""",
"ET-487", 2026, art="ET arts. 485 y 487",
computos=[24000000, pct(24000000, 19), 12000000, pct(12000000, 19)])

add("¿Los descuentos que doy a un intermediario reducen la base del IVA?",
"""Sí, con las condiciones del art. 454.

El art. 454 del ET: no forman parte de la base gravable los **descuentos efectivos** que consten en la factura o documento equivalente, siempre que **no estén sujetos a ninguna condición** y resulten **normales según la costumbre comercial**.

**Y hay una regla específica para intermediarios:** el art. 497 permite calcular como descuento imputable al período el importe de aplicar la tarifa sobre el **valor neto liquidado al tercero**.

**Ejemplo.** Venta por $50.000.000 con descuento incondicional de $3.000.000 al intermediario:

1. Base: $50.000.000 − $3.000.000 = **$47.000.000**
2. IVA al 19%: **$8.930.000**

**Si el descuento fuera condicionado** (por volumen futuro, por ejemplo):

1. No cumple el requisito de "no sujeto a condición"
2. Base: $50.000.000
3. IVA: $9.500.000

**Ojo:** la exclusión de descuentos condicionados es una **interpretación** del requisito legal, no una frase textual del artículo.

**Y con el art. 497:** el descuento del intermediario se calcula sobre el valor neto liquidado al tercero, y exige que el tercero sea responsable del impuesto.""",
"ET-454", 2026, art="ET arts. 454 y 497",
computos=[50000000, 3000000, 47000000, pct(47000000, 19), pct(50000000, 19)])

add("¿El IVA de la chatarra que compro es descontable?",
"""**Sí**, según el art. 437-4 del ET.

Ese artículo: el IVA causado en la venta de chatarra de las partidas 72.04, 74.04 y 76.02 se genera cuando es vendida a las siderúrgicas, y **el impuesto generado dará derecho a impuestos descontables en los términos del art. 485**.

**Ejemplo.** Siderúrgica que compra chatarra por $100.000.000:

1. IVA al 19% (art. 468, 2026): $19.000.000
2. Lo retiene en el **100%** (art. 437-4)
3. Y lo lleva como **IVA descontable** (art. 485)

**Fíjese en la particularidad.** La siderúrgica retiene el 100% del IVA al vendedor y, al mismo tiempo, lo descuenta. El efecto neto es neutro para ella, pero el vendedor no recibe el IVA.

**Ojo con la condición del art. 488:** el descuento exige que la compra sea **costo o gasto** en renta y se destine a **operaciones gravadas**. Si la siderúrgica vende productos exentos, el descuento se limita.

**Y con el art. 490:** si hay operaciones gravadas y excluidas mezcladas, se imputa proporcionalmente.""",
"ET-437-4", 2026, art="ET arts. 437-4, 468, 485, 488 y 490",
computos=[100000000, pct(100000000, 19)])

add("¿Qué pasa si no discrimino el IVA en la factura?",
"""Incumple el art. 511 del ET y expone la base.

El art. 511: los responsables del IVA **deberán entregar factura o documento equivalente por todas las operaciones que realicen**.

**Y el art. 453** agrega la consecuencia en la base: cuando se establece la **inexistencia de factura** o documento equivalente, o cuando estos muestran **valores inferiores al corriente en plaza**, se considera —salvo prueba en contrario— como valor de la operación el **corriente en plaza**.

**Ejemplo.** Venta de $20.000.000 sin discriminar el IVA, con valor de mercado de $25.000.000:

1. La DIAN puede ajustar la base a **$25.000.000**
2. IVA al 19%: $4.750.000 en lugar de $3.800.000
3. Diferencia: **$950.000**, más sanciones

**Ojo con el alcance del art. 511.** No dice "por las operaciones gravadas": dice **por todas**. La obligación cubre el conjunto de operaciones del responsable.

**Y con el art. 463:** la base no puede ser inferior al **valor comercial** en la fecha de la transacción, aunque la factura diga otra cosa.

**Recomendación:** discrimine siempre el impuesto cuando la operación esté gravada; si está excluida o exenta, indíquelo también.""",
"ET-511", 2026, art="ET arts. 453, 463 y 511",
computos=[20000000, 25000000, pct(25000000, 19), pct(20000000, 19), 950000])

add("Compré un servicio a una empresa que no está inscrita como responsable. ¿Puedo descontar el IVA?",
"""**Depende del motivo de la falta de inscripción.**

**Art. 494:** no se puede efectuar descuento alguno por adquisiciones de quienes la DIAN les hubiere **cancelado la inscripción de responsables**, a partir de la publicación de sus nombres en un diario de amplia circulación nacional.

**Art. 495:** tampoco dan derecho a descuento las compras a **proveedores ficticios** o inexistentes declarados por la Administración.

**Pero si la empresa simplemente no es responsable de IVA** (porque está en el régimen no responsable), entonces **no factura IVA**, y no hay nada que descontar.

**Ejemplo.** Servicio de $5.000.000:

| Situación del proveedor | ¿Factura IVA? | ¿Descontable? |
|---|---|---|
| No responsable de IVA | No | No hay IVA que descontar |
| Inscripción cancelada | Sí, pero | **No descontable** (art. 494) |
| Ficticio declarado | Sí, pero | **No descontable** (art. 495) |

**Ojo con la verificación.** Revise el RUT y los listados oficiales **antes** de tomar el IVA como descontable.

**Y con el art. 493:** si el IVA no es descontable, puede tratarse como mayor costo o gasto.""",
"ET-494", 2026, art="ET arts. 493, 494 y 495", computos=[5000000])

add("¿El IVA de un servicio de publicidad para exportaciones es descontable?",
"""**Sí, y además puede dar lugar a devolución.**

**El descuento.** El art. 485, literal a), permite descontar el IVA facturado por servicios. Y el art. 488 exige que la adquisición sea costo o gasto en renta y se destine a **operaciones gravadas**.

**La particularidad de las exportaciones.** Son operaciones **exentas** (art. 479), no gravadas al 19%. Pero el art. 481 las incluye entre los bienes y servicios exentos **con derecho a devolución bimestral**.

**Ejemplo.** Exportador que paga publicidad por $10.000.000 con IVA de $1.900.000:

1. El IVA es descontable si el gasto se destina a la actividad exportadora
2. Como la exportación está en el art. 481, literal a), hay derecho a devolución
3. El art. 489 exige ser **responsable de IVA** para acceder

**Ojo con el prorrateo.** Si el exportador también vende en el mercado interno al 19%, el art. 489 limita la devolución conforme a la proporción de ingresos del art. 481.

**Y con el art. 490:** si el gasto se destina indistintamente a operaciones gravadas y exentas, se imputa proporcionalmente.

**Advertencia:** el servicio de publicidad debe estar **destinado** a la operación de exportación; si promociona ventas internas, no califica.""",
"ET-485", 2026, art="ET arts. 479, 481, 485, 488, 489 y 490",
computos=[10000000, pct(10000000, 19)])

add("¿Puedo descontar el IVA de la energía eléctrica de mi fábrica?",
"""**Sí, si se cumplen los requisitos del art. 488.**

El art. 485, literal a), permite descontar el IVA facturado por la adquisición de **bienes corporales muebles y servicios**. La energía es un servicio.

**Las dos condiciones del art. 488:**
1. que la adquisición sea **costo o gasto** en renta;
2. que se destine a **operaciones gravadas**.

**Ejemplo.** Fábrica que vende productos gravados al 19%, con energía de $8.000.000 mensuales e IVA de $1.520.000:

1. Es costo de producción ✓
2. Se destina a operaciones gravadas ✓
3. IVA descontable: **$1.520.000** al mes

**Y si la fábrica vendiera productos excluidos:**

1. El gasto sigue siendo deducible en renta
2. Pero no se destina a operaciones gravadas
3. El IVA **no es descontable**

**Ojo con el art. 490.** Si la fábrica tiene líneas gravadas y excluidas, el IVA de la energía (un servicio común) se imputa **proporcionalmente** al monto de las operaciones del período.

**Y con el art. 496:** hay plazos para contabilizar el descontable, según la periodicidad de la declaración.""",
"ET-485", 2026, art="ET arts. 485, 488, 490 y 496",
computos=[8000000, pct(8000000, 19)])

add("¿Qué pasa con el IVA si devuelvo una compra y ya la había descontado?",
"""Debe **restarlo del descontable** del período en que ocurre la devolución.

El art. 486 del ET: se ajusta el total de impuestos descontables del período **restando** el impuesto correspondiente a los **bienes gravados devueltos** por el responsable durante el período.

**Ejemplo.** Compra de $40.000.000 con IVA de $7.600.000, descontado en el bimestre anterior. Devuelve la mercancía en el bimestre siguiente:

1. Descontable del período de la devolución: se resta **$7.600.000**
2. Si en ese período el descontable era $12.000.000, queda en **$4.400.000**

**Y con el proveedor.** Él, por su lado, aplica el art. 484: deduce del impuesto generado el IVA de la operación devuelta.

**Ojo con el momento.** El ajuste se hace en el período en que **ocurre la devolución**, no en el de la compra original.

**Y con el parágrafo.** Si la mercancía no se devuelve sino que se **pierde** o se **hurta**, también hay ajuste, salvo que se demuestre que el bien es de fácil destrucción y la pérdida no excede del **3%** de la suma del inventario inicial más las compras.""",
"ET-486", 2026, art="ET arts. 484 y 486",
computos=[40000000, pct(40000000, 19), 12000000, 4400000])

add("¿El IVA que pago en la importación es descontable en el mismo período?",
"""**Sí, pero con condiciones.**

El art. 485, literal b), incluye entre los descontables **el impuesto pagado en la importación de bienes corporales muebles**.

**Las condiciones del art. 488:** que la importación sea **costo o gasto** en renta y se destine a **operaciones gravadas**.

**Y hay un requisito de oportunidad (art. 496):** el descontable se contabiliza en el período de causación o en los plazos siguientes (bimestral: tres bimestres; cuatrimestral: uno).

**Ejemplo.** Importación de mercancía para revender, con IVA pagado de $9.832.500:

1. Es inventario (costo en renta) ✓
2. Se destinará a ventas gravadas ✓
3. IVA descontable: **$9.832.500** en el período correspondiente

**Ojo con la causación.** El IVA de importación se causa al tiempo de la **nacionalización** (art. 429, literal d) y se paga junto con los derechos de aduana. Ese es el momento del descontable.

**Y con la base.** El art. 459: la base es la aduanera **más** los derechos de aduana. No olvide sumarlos antes de calcular el IVA.

**Cuidado:** si el bien importado es **activo fijo**, aplica el art. 491 y el IVA **no** es descontable.""",
"ET-485", 2026, art="ET arts. 429, 459, 485, 488, 491 y 496",
computos=[9832500])

add("¿Puedo descontar el IVA de un regalo que compré para un cliente?",
"""**No**, y además hay IVA por la entrega.

**El descuento.** El art. 488 exige que la adquisición sea costo o gasto en renta y se destine a operaciones gravadas. Un regalo a un cliente difícilmente cumple el requisito de causalidad.

**Y el problema mayor.** El art. 421 del ET, literal a), considera **venta** toda transferencia de dominio **a título gratuito**. Al regalar el bien, usted realiza una venta para efectos de IVA.

**Ejemplo.** Compra de 50 regalos de $80.000 cada uno, con IVA de $15.200 por unidad:

1. IVA pagado: $760.000 → **no descontable**
2. Al regalarlos, se considera venta (art. 421)
3. Base: valor comercial (art. 463) = $4.000.000
4. IVA al 19%: **$760.000** que debe liquidar

**El resultado neto:** pagó $760.000 de IVA en la compra (no descontable, va al gasto) y debe liquidar otros $760.000 por la entrega gratuita.

**Ojo con la salida.** Si el bien se entrega como parte de una campaña publicitaria con contraprestación identificable, la calificación puede cambiar. Pero la entrega gratuita, por regla, se trata como venta.

**Y con el art. 448:** los bienes proporcionados con motivo de un servicio gravado también integran la base.""",
"ET-421", 2026, art="ET arts. 421, 448, 463, 468 y 488",
computos=[80000, 50, 15200, 760000, 4000000])

add("¿El IVA de los servicios públicos de una oficina es descontable si allí también hago gestiones personales?",
"""**Solo en la proporción imputable a la actividad gravada.**

El art. 488 del ET exige que la adquisición se destine a **operaciones gravadas**. Si el servicio se usa parcialmente para fines personales, esa parte no cumple.

**Y el art. 490** prevé la imputación proporcional cuando el destino es **indistinto** entre operaciones gravadas, exentas o excluidas.

**Ejemplo.** Oficina usada 70% para la actividad gravada y 30% personal, con servicios de $2.000.000 e IVA de $380.000:

1. Proporción imputable: 70%
2. IVA descontable: $380.000 × 70% = **$266.000**
3. Los $114.000 restantes no son descontables

**Ojo con la prueba.** El art. 334 faculta a la DIAN para fiscalizar costos y gastos. Un criterio de imputación documentado (metros cuadrados, horas de uso) es la mejor defensa.

**Y con el art. 493:** la parte no descontable puede tratarse como mayor gasto en renta.

**Cuidado con el doble efecto:** si imputa el 70% al descontable y además lleva el 30% restante al gasto, está bien. Lo que no puede es llevar el 100% al descontable **y** el 100% al gasto.""",
"ET-488", 2026, art="ET arts. 334, 488, 490 y 493",
computos=[2000000, pct(2000000, 19), pct(380000, 70), 114000])

add("¿Qué pasa si mi proveedor me factura el IVA pero no lo consigna?",
"""Su descuento **no depende** de que el proveedor consigne.

El art. 485 del ET permite descontar el IVA **facturado** al responsable. La obligación de consignar es del proveedor como responsable (arts. 483 y ss.), no una condición del descuento del comprador.

**Pero hay excepciones importantes:**
- **art. 494:** no hay descuento si el proveedor tiene la inscripción **cancelada**, desde la publicación;
- **art. 495:** no hay descuento si el proveedor es **ficticio** o inexistente declarado.

**Ejemplo.** Compra de $50.000.000 con IVA de $9.500.000 a un proveedor normal que luego no declara:

1. Su IVA descontable: **$9.500.000** (si cumple el art. 488)
2. El incumplimiento del proveedor es problema suyo
3. No hay solidaridad del comprador por el IVA del vendedor

**Ojo con la diferencia entre IVA y retención.** En retención, el agente sí responde por lo que debió retener (art. 437-3). En IVA propio del proveedor, no.

**Y con la verificación.** Si el proveedor resulta ficticio, el descuento se cae (art. 495). Por eso conviene verificar antes de tomar el descuento.""",
"ET-485", 2026, art="ET arts. 485, 494 y 495",
computos=[50000000, pct(50000000, 19)])

add("¿Los servicios de aseo con personas con discapacidad tienen tarifa reducida de IVA?",
"""**Sí: 5%**, con condiciones estrictas.

El numeral 4 del art. 468-3 del ET grava con el **5%** los servicios de **vigilancia, supervisión, conserjería, aseo y temporales de empleo** prestados por personas jurídicas constituidas bajo las formas del numeral 1 del art. 19, **vigiladas por la Superintendencia de Economía Solidaria**, cuyo objeto social exclusivo sea la prestación de esos servicios autorizados, **siempre que se presten mediante personas con discapacidad física o mental** en grados que permitan un adecuado desempeño.

**Requisitos adicionales:**
- que la entidad cumpla **todas las obligaciones laborales y de seguridad social**;
- que la discapacidad esté **certificada por la Junta Regional y Nacional de Invalidez** del Ministerio de Trabajo.

**Y la base es especial:** el numeral dispone que la base del cálculo es **la parte correspondiente al AIU**.

**Ejemplo.** Contrato de aseo por $80.000.000 con AIU del 12%:

1. Base: $9.600.000
2. IVA al 5%: **$480.000**

**Ojo con el "objeto social exclusivo".** Una empresa que además presta otros servicios no califica.

**Y con los descontables:** los prestadores tienen derecho a impuestos descontables **hasta la tarifa allí prevista** (5%).""",
"ET-468-3", 2026, art="ET arts. 19, 462-1 y 468-3",
computos=[80000000, pct(80000000, 12), pct(9600000, 5)])

add("¿El transporte público terrestre de personas paga IVA?",
"""**No.** El numeral 9 del art. 476 del ET exceptúa el **servicio de transporte público, terrestre, fluvial y marítimo de personas** en el territorio nacional, y el de **transporte público o privado nacional e internacional de carga** marítimo, fluvial, terrestre y aéreo. Igualmente excluye el **transporte de gas e hidrocarburos**.

**Es un servicio excluido:** no se causa IVA.

**Ejemplo.** Pasaje de bus de $5.000: no lleva IVA.

**Compare con dos casos vecinos:**
- **transporte aéreo nacional de pasajeros:** el numeral 10 lo excluye solo en **rutas donde no exista transporte terrestre organizado**, y en casos específicos (La Guajira, Nuquí);
- **tiquetes aéreos:** el numeral 5 del art. 468-3 los grava al **5%**.

**Ojo con la consecuencia en descontables.** Al ser un servicio excluido, el IVA de las compras destinadas a esa actividad **no es descontable** (art. 485, con la condición del art. 488). Y si hay operaciones mixtas, aplica el art. 490.

**Y con la responsabilidad:** el art. 442 asigna la responsabilidad del IVA del transporte internacional a la empresa que emite el tiquete. Para el transporte público terrestre excluido, no hay responsable porque no hay impuesto.""",
"ET-476", 2026, art="ET arts. 442, 468-3, 476 y 490")

add("¿Los servicios de educación virtual tienen el mismo tratamiento que la educación presencial?",
"""**No necesariamente.** El art. 476 del ET los trata en numerales distintos.

**Educación presencial (numeral 5):** están exceptuados los servicios de **educación** prestados por establecimientos de educación preescolar, primaria, media e intermedia, superior y especial o no formal, **reconocidos como tales por el Gobierno nacional**, y los prestados por personas naturales a dichos establecimientos.

**Educación virtual (numeral 6):** se exceptúan los servicios de **educación virtual para el desarrollo de contenidos digitales**, de acuerdo con la reglamentación del **Ministerio de Tecnologías de la Información y las Comunicaciones**, prestados en Colombia o en el exterior.

**La diferencia clave.** El numeral 5 exige **reconocimiento del Gobierno nacional** del establecimiento. El numeral 6 se refiere a **contenidos digitales** y remite a la reglamentación del MinTIC.

**Ejemplo.** Un colegio reconocido que dicta clases presenciales: excluido por el numeral 5. Una plataforma que desarrolla contenidos digitales educativos: numeral 6, con sus propios requisitos.

**Ojo con la numeración.** El art. 476 se ha renumerado por reformas; verifique el numeral vigente.

**Y con los descontables:** al ser servicios excluidos, el IVA de las compras no es descontable, salvo imputación proporcional si hay operaciones gravadas (art. 490).""",
"ET-476", 2026, art="ET arts. 476 y 490")

add("¿Los seguros de educación pagan IVA?",
"""**No.** El art. 427 del ET excluye expresamente las **pólizas de seguros de educación** —preescolar, primaria, media o intermedia, superior y especial—, **nacionales o extranjeras**.

**Qué significa.** No son objeto del impuesto: no se causa IVA sobre la prima.

**Ejemplo.** Póliza de seguro educativo con prima anual de $3.000.000: **sin IVA**.

**Compare con otras pólizas del mismo artículo:**
- **seguros de vida** (individual, colectivo, grupo, accidentes personales): excluidos;
- **enfermedades catastróficas** que deban contratar las EPS: excluidas;
- **seguros de educación**: excluidos.

**Y con lo que sí está gravado:** los **planes de medicina prepagada** y las pólizas de cirugía y hospitalización van al **5%** (numeral 3 del art. 468-3). Y los **seguros tomados en el exterior** para bienes en Colombia van al **19%** (art. 476-1), salvo que ya estén gravados en el país de origen.

**Ojo con la causación:** para los seguros gravados, el art. 433 la fija cuando la compañía conoce la emisión de la póliza en su sede principal.""",
"ET-427", 2026, art="ET arts. 427, 433, 468-3 y 476-1",
computos=[3000000])

add("¿Qué pasa si vendo un bien exento y el comprador me pide factura con IVA?",
"""**No puede facturar IVA si el bien es exento o excluido.**

**Si el bien está excluido (art. 424):** no se causa el impuesto. Facturar IVA sería cobrar un impuesto que no existe.

**Si el bien está exento (art. 477):** se factura a **tarifa 0%**. Se discrimina la operación como exenta, pero el IVA es cero.

**Ejemplo.** Venta de carne (exenta, art. 477) por $10.000.000:

1. Factura con IVA a tarifa **0%**
2. Total: $10.000.000
3. No se cobra impuesto

**Y si el comprador insiste en que le "cargue" el 19%:**

1. Estaría cobrando un impuesto no causado
2. Ese valor no sería IVA: sería un mayor precio
3. Y podría generar problemas al comprador si lo toma como descontable

**Ojo con la diferencia entre exento y excluido en la factura.** En el exento se discrimina la tarifa 0%; en el excluido simplemente no aparece el impuesto.

**Y con el art. 511:** la obligación es entregar factura por **todas** las operaciones, incluso las no gravadas.

**Recomendación:** si hay duda sobre la clasificación, consulte la subpartida arancelaria antes de facturar.""",
"ET-477", 2026, art="ET arts. 424, 477 y 511",
computos=[10000000])

add("¿El IVA de los libros que compro para revender es descontable?",
"""**Depende de si la venta del libro está gravada.**

**Los libros científicos y culturales** están **exentos** (art. 478), con calificación del Gobierno nacional. Una venta exenta es a tarifa 0%.

**La consecuencia en descontables.** El art. 488 exige que la adquisición se destine a **operaciones gravadas**. Si usted solo vende libros exentos, el IVA de la compra **no es descontable**.

**Y hay una regla específica:** el art. 439 del ET dice que los comerciantes **no son responsables** del IVA en lo concerniente a las ventas de **bienes exentos**.

**Ejemplo.** Librería que solo vende libros exentos:

1. Compra libros con IVA de $1.900.000
2. Los vende a tarifa 0%
3. El IVA de la compra **no es descontable**
4. Va como mayor costo de la mercancía

**Ojo con la mezcla.** Si la librería también vende artículos gravados (papelería, por ejemplo), el IVA de gastos comunes se imputa **proporcionalmente** (art. 490).

**Y con la calificación.** El art. 478 exige que los libros sean de carácter **científico y cultural**, según calificación oficial. No todo libro impreso entra automáticamente.""",
"ET-478", 2026, art="ET arts. 439, 478, 488 y 490",
computos=[1900000])

add("¿Los servicios turísticos a extranjeros tienen IVA?",
"""Dependen del art. 481, literal d).

El art. 481 del ET incluye entre los exentos **con derecho a devolución bimestral** los **servicios turísticos prestados a residentes en el exterior** que sean **utilizados en territorio colombiano**, **originados en paquetes vendidos por agencias, operadores u hoteles inscritos en el registro nacional de turismo**, según las funciones asignadas y conforme a la Ley 300 de 1996.

**Y precisa:** en el caso de los **servicios hoteleros**, la exención rige **independientemente de que el responsable del pago sea el huésped no residente o la agencia de viaje**.

**Condiciones:**
1. destinatario **residente en el exterior**;
2. servicio **utilizado en Colombia**;
3. origen: **paquete vendido** por agencia, operador u hotel **inscrito**.

**Ejemplo.** Paquete de hotel vendido a un turista extranjero por $4.000.000:

1. Exento con derecho a devolución (art. 481, literal d)
2. El hotel debe estar inscrito en el registro nacional de turismo

**Ojo:** una **venta suelta** a un turista no es un paquete turístico. Para ese caso hay que mirar otras reglas.

**Y con el art. 489:** la devolución exige ser responsable de IVA y prorratear si hay ingresos gravados mezclados.""",
"ET-481", 2026, art="ET arts. 481 y 489",
computos=[4000000])

add("¿El IVA de un servicio de catering para una empresa es descontable?",
"""**Sí, si cumple el art. 488.**

**La calificación.** El art. 426 del ET dispone que el expendio de comidas y bebidas preparadas, incluido el **catering**, se entiende como **prestación de servicio**, no como venta de bienes.

**El descuento.** El art. 485, literal a), permite descontar el IVA facturado por servicios. Y el art. 488 exige que sea costo o gasto en renta y se destine a operaciones gravadas.

**Ejemplo.** Catering para una reunión de negocios por $3.000.000 con IVA de $570.000:

1. Es gasto en renta ✓
2. Se destina a la actividad gravada ✓
3. IVA descontable: **$570.000**

**Ojo con la deducibilidad en renta.** Un gasto de alimentación puede tener limitaciones en renta que no están en la fuente consultada. Si no es deducible en renta, tampoco es descontable en IVA (art. 488).

**Y con el art. 490:** si la empresa tiene operaciones gravadas y excluidas, se imputa proporcionalmente.

**Cuidado:** el catering para empleados puede tener tratamiento distinto al catering para clientes. La calificación del gasto decide.""",
"ET-426", 2026, art="ET arts. 426, 485, 488 y 490",
computos=[3000000, pct(3000000, 19)])

add("¿Qué pasa con el IVA de un bien que retiré del inventario para uso propio?",
"""Se considera **venta** y debe liquidarse el IVA.

El art. 421 del ET, literal b), considera venta **los retiros de bienes corporales muebles e inmuebles hechos por el responsable para su uso o para formar parte de los activos fijos de la empresa**.

**Y la base:** el art. 458 del ET: en los retiros del literal b), la base gravable es el **valor comercial de los bienes**.

**Ejemplo.** Retiro de mercancía cuyo valor comercial es $8.000.000:

1. Se considera venta (art. 421, literal b)
2. Base: **$8.000.000** (art. 458)
3. IVA al 19% (art. 468, 2026): **$1.520.000**

**Y con el IVA descontable.** Si había descontado el IVA de esa mercancía al comprarla, el retiro no genera un ajuste negativo automático: la operación se trata como venta y genera IVA.

**Ojo con la diferencia entre retiro y devolución.** El retiro para uso propio es **venta**; la devolución al proveedor es otra figura (arts. 484 y 486).

**Y con el parágrafo 1 del art. 420:** la exclusión de los activos fijos aplica a su **venta posterior**, no al retiro. El retiro del literal b) del art. 421 se grava.""",
"ET-421", 2026, art="ET arts. 420, 421, 458 y 468",
computos=[8000000, pct(8000000, 19)])

add("¿El IVA de la publicidad en redes sociales del exterior es descontable?",
"""**Depende de cómo se facture y de si el servicio se ubica en Colombia.**

**La ubicación.** El parágrafo 3 del art. 420 del ET: los servicios prestados desde el exterior se entienden prestados **en el territorio nacional** cuando el usuario directo o destinatario tiene en Colombia su residencia fiscal, domicilio, establecimiento permanente o sede de actividad.

**La consecuencia.** Si el servicio se ubica en Colombia y no está excluido, causa IVA. Y el IVA pagado en la importación de servicios puede ser descontable si cumple el art. 488.

**Ejemplo.** Publicidad de $10.000.000 contratada con una plataforma extranjera:

1. Servicio ubicado en Colombia (parágrafo 3 del art. 420)
2. IVA al 19%: **$1.900.000**
3. Descontable si es gasto en renta y se destina a operaciones gravadas

**Ojo con la retención.** Además del IVA, puede haber retención de renta del **10%** (art. 408, presencia económica significativa) o del **20%** si se califica como servicio técnico.

**Y con el mecanismo de pago.** El parágrafo 2 del art. 408 designa a las emisoras de tarjetas y pasarelas como agentes de retención. En la práctica, la retención la aplica el intermediario de pago.

**Cuidado:** si la plataforma no está registrada en Colombia, el IVA puede no facturarse y el contribuyente debe autoliquidarlo. Ese procedimiento no está detallado en la fuente.""",
"ET-485", 2026, art="ET arts. 408, 420, 485 y 488",
computos=[10000000, pct(10000000, 19)])
