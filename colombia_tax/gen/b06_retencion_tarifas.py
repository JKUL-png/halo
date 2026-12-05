# -*- coding: utf-8 -*-
"""Lote 6: retencion en la fuente - tarifas y calculos (32 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿A qué dividendos se les practica retención en la fuente?",
"""El art. 389 del ET distingue varios supuestos.

Están sometidos a retención:
1. los dividendos y participaciones percibidos por **sociedades u otras entidades extranjeras**;
2. los percibidos por **personas naturales extranjeras sin residencia** en Colombia;
3. los percibidos por **sucesiones ilíquidas de causantes extranjeros** que no eran residentes;
4. igualmente, los dividendos y participaciones que perciban **socios, accionistas, asociados y suscriptores** en los casos que el artículo señala.

**Por qué importa.** No todos los dividendos tienen el mismo tratamiento: depende de quién los recibe y de si provienen de utilidades gravadas o no gravadas.

**Conexión con el art. 242.** Para personas naturales residentes, la tarifa de los dividendos provenientes de utilidades **no constitutivas de renta** es la del art. 241; los provenientes de utilidades **gravadas** van a la tarifa del art. 240. Y el parágrafo del art. 242 fija la tabla de retención con un umbral de **1.090 UVT**.

**Ojo:** este artículo dice a quién se retiene; la tarifa está en los arts. 390, 391 y 242.""",
["ET-389", "ET-242"], 2026, art="ET arts. 242, 389, 390 y 391")

add("¿Cuál es la tarifa máxima de retención sobre dividendos?",
"""**35%.** Ese es el techo legal.

El art. 390 del ET: la tarifa aplicable a los dividendos y participaciones contemplados en el **art. 49** será la que **determine el Gobierno Nacional**, y **en ningún caso** la tarifa podrá sobrepasar el **treinta y cinco por ciento (35%)**.

**Qué significa.** El artículo no fija la tarifa: fija el límite y remite al Gobierno. Para el caso concreto hay que buscar la tarifa vigente, no suponer el 35%.

**Ejemplo.** Dividendo de $100.000.000: la retención máxima posible sería $35.000.000, pero la tarifa aplicable puede ser menor.

**Distinción importante.** El art. 391 del ET remite a otras tarifas para los dividendos de los arts. 245, 246 y 247, y precisa que **si se capitalizan en la sociedad simultáneamente con el pago o abono en cuenta, no habrá retención**.

**Cuidado:** el 35% es un tope, no una tarifa por defecto.""",
"ET-390", 2026, art="ET arts. 49, 390 y 391", computos=[pct(100000000, 35)])

add("Si capitalizo los dividendos en vez de retirarlos, ¿me retienen?",
"""**No.** El art. 391 del ET lo dice expresamente: la tarifa de retención para los dividendos y participaciones del **inciso primero del art. 245** es la señalada en ese artículo, **salvo que se capitalicen en la sociedad simultáneamente con el pago o abono en cuenta, en cuyo caso no habrá retención**.

**Qué implica.** La retención se activa con el pago o abono; si el dividendo se convierte en capital en el mismo momento, no hay pago que retener.

**Y para los arts. 246 y 247**, el mismo artículo dispone que la retención se efectúa **a las mismas tarifas allí previstas**.

**Ejemplo.** Utilidad distribuida de $50.000.000 que el socio decide capitalizar en la asamblea, sin retiro de efectivo: no se practica retención en la fuente sobre ese valor.

**Ojo:** la capitalización posterior, después de decretado y pagado el dividendo, no tiene el mismo efecto. El artículo exige que sea **simultánea** con el pago o abono.""",
"ET-391", 2026, art="ET arts. 245, 246, 247 y 391")

add("Le pagué honorarios a un profesional obligado a declarar. ¿Qué tarifa aplico?",
"""La que **señale el Gobierno Nacional**, no la del 10%.

El art. 392 del ET distingue con claridad:
- para honorarios y comisiones percibidos por contribuyentes **no obligados a presentar declaración de renta**: **10%** del pago o abono;
- para los **obligados a declarar**: **la tarifa que señale el Gobierno Nacional**.

**Qué significa.** El Estatuto no trae el porcentaje para los obligados a declarar; está en la reglamentación. Por eso no se puede responder "20%" ni "11%" solo con el artículo.

**Los techos del mismo artículo:** para honorarios, comisiones y arrendamientos, los porcentajes que fije el Gobierno **no pueden sobrepasar el 20%** del pago; para **servicios no profesionales**, el **15%**.

**Ejemplo.** Honorarios de $10.000.000 a un contador obligado a declarar: la retención se calcula con la tarifa del decreto vigente, y en ningún caso podría superar $2.000.000 (20%).

**Advertencia:** confirme la tarifa vigente antes de facturar.""",
"ET-392", 2026, art="ET arts. 365 y 392", computos=[pct(10000000, 20)])

add("¿Qué retención aplica a los servicios integrales de salud de una IPS?",
"""El **2%**.

El art. 392 del ET: los **servicios integrales de salud** que involucran servicios calificados y no calificados, prestados a un usuario por **Instituciones Prestadoras de Salud (IPS)**, que comprenden **hospitalización, radiología, medicamentos, exámenes y análisis de laboratorio clínico**, están sometidos a la tarifa del **dos por ciento (2%)**.

**Ejemplo.** Pago a una IPS por $50.000.000:

1. Base: $50.000.000
2. Tarifa 2%
3. Retención: $50.000.000 × 0,02 = **$1.000.000**

**Condiciones:** que sea un servicio **integral** de salud, prestado por una **IPS**, y que comprenda el conjunto de componentes que el artículo enumera. No es el 2% para cualquier pago a una IPS.

**Contraste:** los servicios de salud para la salud humana están **excluidos de IVA** (art. 476, numeral 1), pero eso no los exonera de retención en renta. Son impuestos distintos.""",
"ET-392", 2026, art="ET arts. 392 y 476", computos=[pct(50000000, 2)])

add("Trabajo en el sector cultural. ¿Tengo una retención especial?",
"""**Sí: 4%**, si su actividad está en la lista del art. 392 del ET.

Ese artículo fija en el **cuatro por ciento (4%)** la retención por honorarios, comisiones y prestación de servicios correspondientes a las **27 actividades de inclusión total de la Cuenta Satélite de Cultura y Economía Naranja del DANE** que el artículo enumera con su código CIIU.

Entre ellas figuran, por ejemplo: edición de libros (5811), edición de periódicos y revistas (5813), producción de películas (5911), postproducción (5912), grabación de sonido y edición de música (5920), publicidad (7310), actividades especializadas de diseño (7410), fotografía (7420), creación literaria (9001), creación musical (9002), artes plásticas y visuales (9005) y actividades teatrales (9006).

**Ejemplo.** Honorarios de $8.000.000 por diseño gráfico (CIIU 7410):

1. Base: $8.000.000
2. Tarifa 4%
3. Retención: **$320.000**

**Ojo:** la tarifa depende de que la actividad esté **en la lista con su código**; no basta con "ser del sector cultural".""",
"ET-392", 2026, computos=[pct(8000000, 4)])

add("¿Quién retiene en las comisiones que se pagan en la bolsa?",
"""**La respectiva Bolsa.**

El art. 393 del ET: en el caso de comisiones por concepto de **transacciones realizadas en Bolsa**, la retención en la fuente **se efectúa por la respectiva Bolsa**, y se extiende a los pagos que por concepto de comisiones se reciban **de personas naturales**.

Y agrega que a la Bolsa **le son aplicables las disposiciones que regulan la retención en la fuente**.

**Qué implica.** El comisionista no retiene por esa operación: lo hace la Bolsa como agente, por la intervención que tiene en la transacción.

**Ejemplo.** Comisión de $2.000.000 por una operación de bolsa: la Bolsa practica la retención que corresponda y expide el certificado (art. 381).

**Conexión:** el art. 368 define a los agentes por su intervención en la operación; la Bolsa encaja por esa vía, y el art. 393 precisa el caso.""",
"ET-393", 2026, art="ET arts. 368, 381 y 393", computos=[2000000])

add("Arriendo un local por medio de una inmobiliaria. ¿A nombre de quién se consigna la retención?",
"""**A nombre del beneficiario**, el arrendador.

El art. 394 del ET: en el caso de arrendamientos, cuando existe **intermediación**, quien recibe el pago deberá **expedir a quien lo efectuó un certificado** en donde conste el **nombre y NIT del respectivo beneficiario**, y en tal evento **la consignación de la suma retenida se hará a nombre del beneficiario**.

**Qué evita.** Que la retención quede a nombre de la inmobiliaria y el arrendador no pueda acreditarla.

**Ejemplo.** Arriendo de $3.000.000 mensuales pagado a través de una inmobiliaria:

1. El inquilino retiene sobre el pago (art. 392, arrendamientos)
2. La inmobiliaria certifica el nombre y NIT del arrendador
3. La consignación se hace **a nombre del arrendador**
4. El arrendador imputa la retención en su declaración (art. 373)

**Consecuencia práctica.** Exija el certificado con sus datos, no con los del intermediario.""",
"ET-394", 2026, art="ET arts. 373, 392 y 394", computos=[3000000])

add("¿Hay retención sobre los rendimientos financieros que pago?",
"""**Sí.** El art. 395 del ET establece una retención sobre los pagos o abonos en cuenta que efectúen las **personas jurídicas y sociedades de hecho** por concepto de **rendimientos financieros**, tales como **intereses, descuentos, beneficios, ganancias, utilidades** y, en general, lo correspondiente a **rendimientos de capital** o a diferencias entre valor presente y valor futuro de este, **cualesquiera sean las condiciones o denominaciones** que se determinen.

**La amplitud es deliberada:** no importa cómo se llame el pago; si económicamente es rendimiento de capital, cae.

**Ejemplo.** Pago de intereses de $1.000.000 a un particular: se aplica la retención del concepto de rendimientos financieros, a la tarifa vigente.

**Sobre qué se calcula.** El art. 396 del ET aclara que los porcentajes que fije el Gobierno podrán aplicarse **sobre el valor bruto del pago o abono en cuenta** correspondiente al rendimiento.

**Ojo:** la tarifa concreta la fija el Gobierno; el Estatuto no la trae en este artículo.""",
"ET-395", 2026, art="ET arts. 395 y 396", computos=[1000000])

add("¿La retención sobre rendimientos se calcula sobre el valor bruto o neto?",
"""Sobre el **valor bruto**.

El art. 396 del ET: para efectos de la retención en la fuente, los porcentajes que fije el Gobierno **podrán aplicarse sobre el valor bruto del pago o abono en cuenta** correspondiente al respectivo rendimiento.

**Ejemplo.** Rendimiento de $2.000.000 con una tarifa del 7%:

1. Base bruta: $2.000.000
2. Retención: $2.000.000 × 7% = **$140.000**
3. No se descuentan primero comisiones ni gastos para reducir la base

**Por qué importa.** Si se calculara sobre el neto, la retención bajaría artificialmente y el recaudo anticipado se reduciría.

**Relación con el art. 395.** Ese artículo define qué es rendimiento financiero (intereses, descuentos, beneficios, ganancias, utilidades y diferencias entre valor presente y futuro), con independencia de la denominación.

**Y con el art. 397:** en títulos con descuento, el rendimiento y la retención se causan en la **enajenación** del título, sobre la diferencia entre valor nominal y de colocación, o entre adquisición y enajenación.""",
"ET-396", 2026, art="ET arts. 395, 396 y 397", computos=[pct(2000000, 7)])

add("Compré un título con descuento. ¿Cuándo se causa la retención?",
"""En el **momento de la enajenación del título**.

El art. 397 del ET: en el caso de **títulos con descuento**, tanto el **rendimiento** como la **retención** se causan en el momento de la **enajenación** del respectivo título, sobre:

- la **diferencia entre el valor nominal del título y el de colocación**, o
- la **diferencia entre el valor de adquisición y el de enajenación**, cuando este último fuere inferior al de adquisición.

Y si el título es **redimible por un valor superior al nominal**, ese exceso también se considera, en los términos del artículo.

**Ejemplo.** Título con valor nominal de $10.000.000 adquirido en $9.400.000 y enajenado en $9.800.000:

1. Diferencia de adquisición a enajenación: $400.000
2. Ese es el rendimiento sobre el que se calcula la retención
3. No se causa en la compra ni en el vencimiento, sino en la **venta**

**Consecuencia.** Quien mantiene el título hasta el vencimiento no tiene, por esa sola tenencia, el hecho de la retención bajo esta regla.""",
"ET-397", 2026, art="ET arts. 395 y 397", computos=[9800000 - 9400000])

add("¿Hay una tarifa especial para títulos de largo plazo?",
"""**Sí: 4%.**

El art. 397-1 del ET: la tarifa de retención aplicable a los **rendimientos financieros** provenientes de **títulos emitidos por entidades vigiladas por la Superintendencia Bancaria** o de **títulos emitidos en desarrollo de operaciones de deuda pública**, cuyo **período de redención no sea inferior a cinco (5) años**, será del **cuatro por ciento (4%)**.

**Dos condiciones:**
1. que el título sea de los señalados (entidades vigiladas o deuda pública);
2. que el **plazo de redención sea de al menos 5 años**.

**Ejemplo.** Rendimientos de $5.000.000 en un título de deuda pública a 5 años:

1. Base: $5.000.000
2. Tarifa 4%
3. Retención: **$200.000**

**Contraste.** Es una tarifa reducida frente a la general de rendimientos financieros, y premia el plazo largo.

**Ojo:** si el plazo es inferior a 5 años, no aplica este 4% y hay que ir a la tarifa general del concepto.""",
"ET-397-1", 2026, computos=[pct(5000000, 4)])

add("Vendo la casa donde vivo, comprada en 1984. ¿Me reducen la retención?",
"""**Sí, si el inmueble se adquirió antes del 1 de enero de 1987.**

El art. 399 del ET: en la enajenación de la **casa o apartamento de habitación** del contribuyente, **adquirido con anterioridad al 1 de enero de 1987**, el porcentaje de retención **se disminuye** así:

- **10%** si fue adquirido durante 1986;
- **20%** si fue adquirido durante 1985;
- **30%** si fue adquirido durante 1984;
- **40%** si fue adquirido durante 1983;
- **50%** si fue adquirido durante... (y así sucesivamente, según la tabla del artículo).

**Ejemplo.** Venta por $200.000.000, retención general del 1% (art. 398) = $2.000.000. Si la casa se adquirió en 1984, se reduce un 30%:

1. Retención base: $2.000.000
2. Reducción: 30% = $600.000
3. Retención final: **$1.400.000**

**Condiciones:** que sea la **casa o apartamento de habitación** del contribuyente y que la adquisición sea anterior al 1 de enero de 1987.

**Conexión:** el art. 398 fija el 1% general sobre enajenación de activos fijos.""",
"ET-399", 2026, art="ET arts. 398 y 399", computos=[pct(200000000, 1), pct(2000000, 30), pct(200000000, 1) - pct(2000000, 30)])

add("Compro vivienda de interés social. ¿Pagan retención en la fuente?",
"""**No.** El art. 400 del ET: el **otorgamiento, la autorización y el registro** de cualquier **escritura pública** de **compraventa o de hipoteca** de una **vivienda de interés social** de que trata la Ley 9 de 1989 **no requerirá del pago de retenciones en la fuente**.

**Qué cubre.** No solo la compraventa: también la **hipoteca** y los actos de otorgamiento, autorización y registro.

**Por qué importa.** Sin esta excepción, el 1% del art. 398 sobre enajenación de activos fijos se cobraría antes de la escritura y encarecería el acceso a la VIS.

**Ejemplo.** Compraventa de VIS por $120.000.000: no se exige el pago previo de retención para autorizar o registrar la escritura, aunque en una vivienda no VIS la retención del 1% ($1.200.000) se paga antes de la escritura.

**Ojo:** la excepción es para **vivienda de interés social** en los términos de la Ley 9 de 1989; no se extiende a cualquier vivienda.""",
"ET-400", 2026, art="ET arts. 398 y 400", computos=[pct(120000000, 1)])

_v5 = uvt(5, 2026)
add("Soy colocador independiente de juegos de azar. ¿Me retienen?",
f"""**Sí, al 3%, pero solo si sus ingresos diarios superan 5 UVT.**

El art. 401-1 del ET: los ingresos recibidos por los **colocadores independientes** están sometidos a retención en la fuente por renta a la tarifa del **tres por ciento (3%)**. Y precisa: **esta retención solo se aplica cuando los ingresos diarios de cada colocador excedan de 5 UVT**.

**Cuánto son 5 UVT en 2026.** Con la UVT de $52.374:

1. 5 × $52.374 = ${money(_v5.raw)}
2. Art. 868: más de $10.000, al múltiplo de mil
3. Umbral diario: **${_v5.s}**

**Quién retiene.** El mismo artículo: los agentes de retención son las **empresas operadoras o distribuidoras de juegos de suerte y azar**.

**Ejemplo.** Ingresos diarios de $400.000 (superan el umbral): retención del 3% = **$12.000**.

**Ojo:** el umbral es **diario**, no mensual. Se evalúa cada día.""",
"ET-401-1", 2026, computos=[_v5, pct(400000, 3)])

add("Le pagué una indemnización a una empresa extranjera. ¿Retengo?",
"""**Sí**, si la indemnización no es salarial ni de las percibidas por nacionales en demandas contra el Estado.

El art. 401-2 del ET: los pagos o abonos en cuenta por concepto de **indemnizaciones diferentes** a las **indemnizaciones salariales** y a las percibidas por los nacionales como resultado de **demandas contra el Estado** (arts. 45 y 223 del ET) están sometidos a retención por renta **a la tarifa que el artículo señala**, si los beneficiarios son **extranjeros sin residencia en el país**, sin perjuicio de las reglas sobre rentas de fuente nacional.

**Fíjese en lo que el artículo no trae:** la tarifa aparece como un dato que la fuente consultada no muestra completa. Por eso aquí no se puede afirmar un porcentaje.

**Ejemplo.** Indemnización de $20.000.000 a una sociedad extranjera sin domicilio: hay sujeción a retención, pero la tarifa debe confirmarse en la versión vigente del artículo.

**Conexión:** el art. 406 obliga a retener a quienes paguen rentas sujetas a impuesto en Colombia a entidades extranjeras sin domicilio.""",
"ET-401-2", 2026, art="ET arts. 401-2 y 406", computos=[20000000])

add("Despidieron a un empleado que ganaba más de 204 UVT y le pagan indemnización. ¿Hay retención?",
f"""**Sí, al 20%.**

El art. 401-3 del ET: las **indemnizaciones derivadas de una relación laboral o legal y reglamentaria** están sometidas a retención por renta a una tarifa del **veinte por ciento (20%)** para trabajadores que **devenguen ingresos superiores al equivalente de doscientas cuatro (204) UVT**, sin perjuicio de lo dispuesto en el art. 27 de la Ley 488 de 1998.

**Cuánto son 204 UVT en 2026.** Con la UVT de $52.374:

1. 204 × $52.374 = ${money(uvt(204, 2026).raw)}
2. Art. 868: al múltiplo de mil
3. Umbral: **${uvt(204, 2026).s}**

**Ejemplo.** Indemnización de $40.000.000 a un trabajador que supera el umbral:

1. Base: $40.000.000
2. Tarifa 20%
3. Retención: **$8.000.000**

**Ojo:** la condición se mide por el **ingreso del trabajador**, no por el monto de la indemnización. Y la norma remite a la Ley 488 de 1998, que puede modificar el tratamiento.""",
"ET-401-3", 2026, computos=[uvt(204, 2026), pct(40000000, 20)])

_v48 = uvt(48, 2026)
add("Me gané un premio en efectivo. ¿Cuándo me retienen?",
f"""**En el momento del pago.**

El art. 402 del ET: cuando se trate de pagos por concepto de **premios de loterías, rifas, apuestas y similares**, el impuesto de **ganancias ocasionales** debe ser retenido por las **personas naturales o jurídicas encargadas de efectuar el pago**, **en el momento del mismo**.

**Qué implica.** No hay plazo posterior: la retención se hace cuando se entrega el premio.

**Ejemplo.** Premio de $50.000.000 pagado por una lotería: la entidad retiene el impuesto de ganancias ocasionales antes de entregar el neto.

**Conexión con el art. 404-1.** Ese artículo pone un umbral: la retención sobre pagos por loterías, rifas, apuestas y similares **se efectúa cuando el valor del pago sea superior a 48 UVT**. En 2026, 48 UVT equivalen a **${_v48.s}** (48 × $52.374 = ${money(_v48.raw)}, aproximado por el art. 868).

**Y con el art. 404:** las apuestas se rigen por el mismo tratamiento que las loterías.""",
"ET-402", 2026, art="ET arts. 402, 404 y 404-1", computos=[_v48])

add("Me gané un premio en especie. ¿Cómo se paga la retención?",
"""Se puede pagar **dentro de los seis meses siguientes** a la causación, con garantía.

El art. 403 del ET: para los efectos del artículo anterior, los **premios en especie** tendrán el valor que se les asigne en el **respectivo plan de premios**, el cual **no podrá ser inferior al valor comercial**.

Y en ese caso, **el monto de la retención podrá cancelarse dentro de los seis meses siguientes a la causación de la ganancia**, **previa garantía constituida en la forma que establezca el reglamento**.

**Dos reglas:**
1. **valoración:** el del plan de premios, con piso en el valor comercial;
2. **plazo:** hasta seis meses, pero solo con garantía.

**Ejemplo.** Premio de un carro avaluado en $80.000.000: la retención se calcula sobre ese valor y puede pagarse dentro de los seis meses siguientes, constituyendo la garantía exigida.

**Sin garantía**, no se accede al plazo y aplica la regla general del art. 402: retención al momento del pago.""",
"ET-403", 2026, art="ET arts. 402 y 403", computos=[80000000])

add("¿Las apuestas tienen el mismo tratamiento que las loterías?",
f"""**Sí, en materia de retención.** El art. 404 del ET: las **apuestas** se regirán por el **mismo tratamiento que se aplique a los ingresos por concepto de loterías**.

**Qué implica.** Se aplican las reglas de:
- art. 402: retención en el **momento del pago**, por quien está encargado de pagar;
- art. 404-1: la retención se efectúa cuando el pago **supere 48 UVT**;
- art. 403: para premios en especie, valoración por el plan de premios y plazo de seis meses con garantía.

**Cuánto son 48 UVT en 2026.** Con la UVT de $52.374: 48 × $52.374 = ${money(_v48.raw)}, aproximado a **${_v48.s}** por el art. 868.

**Ejemplo.** Apuesta ganadora de $1.000.000: supera el umbral, así que se practica la retención correspondiente al momento del pago.

**Ojo:** el artículo iguala el **tratamiento de retención**, no necesariamente el régimen de IVA de los juegos de suerte y azar (art. 420).""",
"ET-404", 2026, art="ET arts. 402, 403, 404 y 404-1", computos=[_v48])

add("¿Desde qué monto hay retención en premios de lotería?",
f"""Desde que el pago **supere 48 UVT**.

El art. 404-1 del ET: la retención en la fuente sobre los pagos o abonos en cuenta por concepto de **loterías, rifas, apuestas y similares** se efectuará cuando el valor del correspondiente pago **sea superior a 48 UVT**.

**Cuánto son 48 UVT en 2026.** Con la UVT de $52.374:

1. 48 × $52.374 = ${money(_v48.raw)}
2. Art. 868: más de $10.000, al múltiplo de mil
3. Umbral: **${_v48.s}**

**Detalle:** el artículo dice "**superior a**", no "igual o superior". Un pago exactamente en el umbral no activa la retención.

**Ejemplo.** Premio de $3.000.000 en 2026: supera el umbral y se practica retención al momento del pago (art. 402).

**Ojo:** el umbral está en UVT, así que cambia cada año con el valor de la UVT. Por eso la cifra en pesos de 2026 no sirve para 2025 ni para 2027.""",
"ET-404-1", 2026, computos=[_v48])

add("Contraté un profesor extranjero por tres meses. ¿Qué retención le aplico?",
"""**7%**, si cumple las condiciones.

El art. 409 del ET: en el caso de **profesores extranjeros sin residencia en el país**, contratados por **períodos no superiores a cuatro (4) meses** por **instituciones de educación superior aprobadas por el ICFES**, **únicamente se causará impuesto sobre la renta a la tarifa del siete por ciento (7%)**. Ese impuesto **será retenido en la fuente en el momento del pago o abono en cuenta**.

**Tres condiciones:**
1. profesor **extranjero sin residencia**;
2. contrato de **máximo 4 meses**;
3. institución de educación superior **aprobada por el ICFES**.

**Ejemplo.** Honorarios de $12.000.000 por tres meses:

1. Base: $12.000.000
2. Tarifa 7%
3. Retención: **$840.000**

**Ojo con el plazo.** Si el contrato supera los 4 meses, no aplica el 7% y hay que ir a las tarifas generales de servicios (art. 392 o art. 408, según el caso).

**Nota:** "únicamente se causará impuesto a la tarifa del 7%" sugiere un tratamiento especial del ingreso, no solo de la retención.""",
"ET-409", 2026, computos=[pct(12000000, 7)])

add("Firmé un contrato llave en mano con una empresa extranjera. ¿Qué retención aplica?",
"""**1%**, si el contratista es extranjero sin domicilio en el país.

El art. 412 del ET: en los contratos **"llave en mano"** y demás contratos de **confección de obra material**, se considera **renta de fuente nacional** para el contratista **el valor total del contrato**. El contratante efectúa, a cargo del contratista y a favor del Tesoro Nacional, retención sobre el **valor bruto de la totalidad de los pagos** que haga en desarrollo del contrato.

**La tarifa depende de quién es el contratista:**
- sociedades o entidades **extranjeras sin domicilio**, personas naturales sin residencia o sucesiones ilíquidas de extranjeros no residentes: **1%**;
- **demás contratistas**: la misma tarifa aplicable a los colombianos residentes o domiciliados, según las normas vigentes al momento del pago.

**Ejemplo.** Contrato llave en mano con sociedad extranjera por $1.000.000.000:

1. Base: valor bruto de los pagos
2. Tarifa 1%
3. Retención: **$10.000.000**

**Ojo:** la base es el **valor total del contrato**, no el margen ni la utilidad.""",
"ET-412", 2026, computos=[pct(1000000000, 1)])

add("¿A qué contratos aplica la retención de llave en mano?",
"""Solo a los contratos **celebrados, modificados o prorrogados a partir del 24 de diciembre de 1986**.

El art. 413 del ET: las disposiciones referidas a los contratos **llave en mano**, contratos de **prestación de servicios técnicos** y demás contratos de **confección de obra material** se aplican **únicamente a los contratos que se celebren, modifiquen o prorroguen a partir del 24 de diciembre de 1986**.

Y en lo relativo a **modificaciones o prórrogas** de contratos celebrados con anterioridad a esa fecha, se aplican las disposiciones que el artículo indica.

**Qué implica.** Es una norma de **vigencia temporal**: la retención del art. 412 no se aplica a contratos anteriores a esa fecha, salvo que se modifiquen o prorroguen.

**Ejemplo.** Contrato llave en mano firmado en 1985 y prorrogado en 2026: la prórroga lo trae al régimen actual, así que la retención del art. 412 sí aplica sobre los pagos de la prórroga.

**Utilidad.** Antes de aplicar el 1% del art. 412, verifique la fecha y las modificaciones del contrato.""",
"ET-413", 2026, art="ET arts. 412 y 413")

add("Arrendé maquinaria de construcción a una empresa extranjera. ¿Cuánto retengo?",
"""**2%**, si se cumplen las condiciones del art. 414 del ET.

Ese artículo: la retención aplicable a los **pagos al exterior** por concepto de **arrendamiento de maquinaria para construcción, mantenimiento o reparación de obras civiles**, que efectúen los **constructores colombianos** en desarrollo de contratos que hayan sido objeto de **licitaciones públicas internacionales**, será del **2%** del respectivo pago.

**Cuatro condiciones:**
1. pago **al exterior**;
2. arrendamiento de **maquinaria** para construcción, mantenimiento o reparación de obras civiles;
3. pagador: **constructor colombiano**;
4. contrato objeto de **licitación pública internacional**.

**Ejemplo.** Arriendo de maquinaria por $300.000.000:

1. Base: $300.000.000
2. Tarifa 2%
3. Retención: **$6.000.000**

**Contraste con el art. 408.** Ese artículo grava los arrendamientos a no residentes al **20%** como regla general. El 2% del art. 414 es una tarifa especial y exige acreditar todas sus condiciones.""",
"ET-414", 2026, art="ET arts. 408 y 414", computos=[pct(300000000, 2)])

add("¿Qué tarifa de retención aplica a un pago que no está en ningún artículo especial?",
"""El **15%** sobre el valor bruto.

El art. 415 del ET: **en los demás casos**, relativos a pagos o abonos en cuenta por conceptos **no contemplados en los artículos anteriores**, diferentes a ganancias ocasionales, la tarifa será del **quince por ciento (15%)** sobre el valor bruto del respectivo pago o abono en cuenta.

**Y para ganancias ocasionales: 10%** sobre el valor bruto (inciso 2).

**Ejemplo.** Pago de $10.000.000 por un concepto no listado en los arts. 392 a 414:

1. Base bruta: $10.000.000
2. Tarifa 15%
3. Retención: **$1.500.000**

**Cómo funciona el artículo.** Es una **cláusula de cierre**: evita que un concepto quede sin retención por no estar expresamente listado. Pero no se aplica si hay norma especial, ni a ganancias ocasionales.

**Parágrafo:** la retención del 10% para ganancias ocasionales **no aplica a los inversionistas de portafolio**, para quienes rige la tarifa del art. 18-1.""",
"ET-415", 2026, art="ET arts. 18-1 y 415", computos=[pct(10000000, 15)])

add("¿La retención por ganancias ocasionales es del 15%?",
"""**No: del 10%.**

El art. 415 del ET, inciso 2: en el caso de las **ganancias ocasionales**, la retención en la fuente será del **diez por ciento (10%)** sobre el valor bruto del respectivo pago o abono en cuenta.

**El 15% es para otra cosa:** aplica a los pagos por conceptos no contemplados en los artículos anteriores, **diferentes a ganancias ocasionales**.

**Ejemplo comparativo.** Pago bruto de $50.000.000:

| Concepto | Tarifa | Retención |
|---|---|---|
| Ganancia ocasional | 10% | $5.000.000 |
| Concepto no listado (art. 415) | 15% | $7.500.000 |

**Parágrafo del artículo:** la retención del 10% sobre ganancias ocasionales **no es aplicable a los inversionistas de portafolio**, cuya tarifa es la del art. 18-1.

**Ojo:** para premios de loterías, rifas y apuestas hay reglas específicas (arts. 402 a 404-1), incluido el umbral de 48 UVT.""",
"ET-415", 2026, art="ET arts. 18-1, 402, 404-1 y 415", computos=[pct(50000000, 10), pct(50000000, 15)])

add("¿Cuánto se retiene por administración o dirección pagada al exterior?",
"""**33%.**

El art. 408 del ET: los pagos o abonos en cuenta por concepto de **administración o dirección** de que trata el **art. 124** del Estatuto, realizados a **personas no residentes o no domiciliadas en el país**, están sujetos a una retención en la fuente del **treinta y tres por ciento (33%)**.

**Ejemplo.** Pago de $200.000.000 por administración:

1. Base: $200.000.000
2. Tarifa 33%
3. Retención: **$66.000.000**

**Por qué es tan alta.** Busca evitar la erosión de la base por servicios de gestión prestados desde el exterior a vinculadas.

**Compare con otras tarifas del mismo art. 408:**
- consultorías y servicios técnicos: **20%**;
- intereses a no residentes en créditos de un año o más: **15%**;
- presencia económica significativa: **10%**;
- leasing de naves y aerodinos: **1%**.

**Ojo:** la calificación como "administración o dirección" depende del art. 124, no del nombre que le den al contrato.""",
"ET-408", 2026, art="ET arts. 124 y 408", computos=[pct(200000000, 33)])

add("Una plataforma extranjera me vende servicios digitales sin tener sucursal aquí. ¿Hay retención?",
"""**Sí, al 10%**, si hay presencia económica significativa.

El art. 408 del ET: los pagos o abonos en cuenta por concepto de la **venta de bienes y/o prestación de servicios** realizada por **personas no residentes o entidades no domiciliadas** en el país **con presencia económica significativa en Colombia**, a favor de clientes o usuarios ubicados en el territorio nacional, que **no se enmarquen en los demás supuestos** de ese artículo, están sujetos a una tarifa del **diez por ciento (10%)** sobre el **valor total del pago**.

Y la DIAN **podrá regular la forma de aplicación** de esa retención.

**Ejemplo.** Suscripción anual de $12.000.000 a una plataforma extranjera con presencia económica significativa:

1. Base: $12.000.000
2. Tarifa 10%
3. Retención: **$1.200.000**

**El parágrafo 2** del artículo señala como agentes de retención, entre otros, a las **entidades emisoras de tarjetas**, los **vendedores de tarjetas prepago**, los **recaudadores de efectivo**, las **pasarelas de pago** y los agentes del art. 368.

**Ojo:** "presencia económica significativa" es un concepto del artículo; no toda plataforma extranjera lo cumple.""",
"ET-408", 2026, art="ET arts. 368 y 408", computos=[pct(12000000, 10)])

add("Financié un proyecto de infraestructura a 10 años. ¿Qué retención aplica a los intereses?",
"""**5%**, si se cumplen las condiciones del art. 408 del ET.

Ese artículo: los pagos por **rendimientos financieros o intereses** realizados a **personas no residentes o no domiciliadas** en el país, originados en **créditos o valores de contenido crediticio** por término **igual o superior a ocho (8) años**, destinados a la financiación de **proyectos de infraestructura bajo el esquema de Asociaciones Público-Privadas** de la Ley 1508 de 2012, están sujetos a una retención del **cinco por ciento (5%)** del valor del pago o abono.

**Ejemplo.** Intereses de $500.000.000:

1. Base: $500.000.000
2. Tarifa 5%
3. Retención: **$25.000.000**

**Condiciones acumulativas:** plazo ≥ 8 años, destino a infraestructura APP de la Ley 1508, y beneficiario no residente.

**Contraste:** la regla general para intereses a no residentes en créditos de **un año o más** es del **15%**. El 5% es un incentivo por plazo y destino.

**Ojo:** si el plazo es menor a 8 años, no aplica el 5%.""",
"ET-408", 2026, computos=[pct(500000000, 5)])

add("¿Qué retención hay por leasing de un avión con empresa extranjera?",
"""**1%.**

El art. 408 del ET: los pagos o abonos en cuenta originados en **contratos de leasing sobre naves, helicópteros y/o aerodinos**, así como sus partes, que se celebren directamente o a través de compañías de leasing con **empresas extranjeras sin domicilio en Colombia**, están sujetos a una tarifa de retención del **uno por ciento (1%)**.

**Ejemplo.** Canon de leasing de $2.000.000.000 anuales:

1. Base: $2.000.000.000
2. Tarifa 1%
3. Retención: **$20.000.000**

**Compare con otras tarifas del mismo art. 408:**
- rendimientos financieros de créditos de un año o más a no residentes: **15%**;
- prima cedida por reaseguros: **1%**;
- administración o dirección: **33%**;
- consultorías y servicios técnicos: **20%**.

**Ojo:** el 1% es para **leasing** de esos bienes, no para su compra ni para su arrendamiento simple. La calificación del contrato determina la tarifa.""",
"ET-408", 2026, computos=[pct(2000000000, 1)])

add("Pagué una prima de reaseguro a una reaseguradora del exterior. ¿Retengo?",
"""**Sí, al 1%.**

El art. 408 del ET: los pagos o abonos en cuenta por concepto de **prima cedida por reaseguros** realizados a **personas no residentes o no domiciliadas** en el país están sujetos a retención en la fuente por renta y complementarios del **uno por ciento (1%)**.

**Ejemplo.** Prima cedida de $800.000.000:

1. Base: $800.000.000
2. Tarifa 1%
3. Retención: **$8.000.000**

**Qué es.** La prima que una aseguradora colombiana cede a una reaseguradora extranjera para repartir el riesgo. Es un pago al exterior con tarifa reducida.

**Contraste:** los pagos por **consultorías y servicios técnicos** al exterior van al **20%**, y los de **administración o dirección**, al **33%**. El 1% del reaseguro es una tarifa específica del sector.

**Ojo:** si el pago es por un concepto distinto (por ejemplo, servicios de administración de la reaseguradora), no aplica el 1%.""",
"ET-408", 2026, computos=[pct(800000000, 1)])
