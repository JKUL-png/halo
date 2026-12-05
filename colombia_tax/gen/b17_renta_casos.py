# -*- coding: utf-8 -*-
"""Lote 17: renta PN - casos integradores (35 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("Soy empleado y arriendo un apartamento. ¿Cómo armo mi declaración de renta?",
"""Por cédulas. Su salario y el arriendo van a la **misma cédula general**, pero se depuran distinto.

**Cédula general (art. 336):**

**Paso 1 — ingresos.** Salario + arriendos.
**Paso 2 — no constitutivos.** Los que apliquen (por ejemplo, cesantía exenta).
**Paso 3 — rentas exentas y deducciones**, con tope del 40% y 1.340 UVT.
**Paso 4 — costos y gastos del arriendo** (numeral 4), imputables a esa renta.

**Ejemplo con cifras.**

1. Salario: $100.000.000
2. Arriendos: $30.000.000
3. Gastos del arriendo (administración, predial, reparaciones): $5.000.000
4. Ingresos: $130.000.000
5. Menos gastos del arriendo: $125.000.000
6. Renta exenta del 25% sobre pagos laborales: 25% de $100.000.000 = $25.000.000 (bajo el tope de 790 UVT = """ + conv(790) + """)
7. Tope del 40% de $125.000.000 = $50.000.000 → cabe
8. Renta líquida: $125.000.000 − $25.000.000 = **$100.000.000**

**Dos precisiones:**
- el 25% se calcula **solo sobre los pagos laborales**, no sobre el arriendo;
- los gastos del arriendo no compiten con el 40%.

**Y el arriendo es renta de capital** (art. 335, numeral 2).""",
"ET-336", 2026, art="ET arts. 335 y 336",
computos=[100000000, 30000000, 5000000, 130000000, 125000000,
          pct(100000000, 25), uvt(790, 2026), pct(125000000, 40)])

add("Trabajo en relación de dependencia y además doy clases particulares. ¿Se suman?",
"""**Sí, en la misma cédula general**, pero con tratamientos distintos.

**El salario** es renta de trabajo con relación laboral: no admite costos ni gastos, solo deducciones y rentas exentas.

**Las clases particulares** son renta de trabajo **sin** relación laboral: admiten costos y gastos, o la renta exenta del 25%, **a elección** (art. 336, numeral 4).

**Ejemplo.**

1. Salario: $80.000.000
2. Clases particulares: $24.000.000
3. Gastos de las clases (materiales, transporte): $6.000.000

**Opción A — gastos:**
- Ingresos: $104.000.000
- Menos gastos: $98.000.000
- 25% solo sobre el salario: $20.000.000
- Base: $78.000.000

**Opción B — 25% sobre ambos:**
- 25% de $104.000.000 = $26.000.000 (bajo el tope de 790 UVT)
- Base: $78.000.000

**Aquí las dos opciones coinciden.** Pero ojo: la opción B no permite restar los gastos, y la A sí. Si los gastos fueran $15.000.000, la opción A ganaría.

**Ojo:** no se puede tomar el 25% sobre las clases **y** restar sus gastos a la vez.""",
"ET-336", 2026, art="ET arts. 206 y 336",
computos=[80000000, 24000000, 6000000, 104000000, 98000000,
          pct(80000000, 25), pct(104000000, 25), 78000000, uvt(790, 2026), 15000000])

add("Soy pensionado y arriendo dos locales. ¿Cómo tributo?",
"""En **dos cédulas distintas**, y eso tiene consecuencias.

**La pensión** va a la cédula de **pensiones** (art. 330, literal b), con la exención de **1.000 UVT del pago mensual** (art. 206, numeral 5). En 2026: """ + conv(1000) + """ mensuales.

**Los arriendos** van a la cédula **general** (renta de capital), con costos y gastos imputables (art. 336, numeral 4).

**Ejemplo.**

1. Pensión: $40.000.000 mensuales → **por debajo** del umbral, así que exenta
2. Arriendos: $60.000.000 al año, con gastos de $8.000.000
3. Renta líquida de la cédula general: $60.000.000 − $8.000.000 = **$52.000.000**
4. Renta líquida de la cédula de pensiones: **$0** (exenta)
5. Renta líquida gravable: **$52.000.000**

**Dos consecuencias de la separación:**
- las rentas exentas de una cédula **no se aplican en la otra** (art. 332);
- el límite del 40% se aplica **dentro** de la cédula general, no sobre el total.

**Ojo:** si la pensión superara el umbral, la parte gravada quedaría en la cédula de pensiones, y **no** se podría compensar con los gastos del arriendo.""",
"ET-330", 2026, art="ET arts. 206, 330, 332 y 336",
computos=[40000000, 60000000, 8000000, 52000000, uvt(1000, 2026)])

add("Vendí un local que tenía arrendado. ¿Dónde va esa ganancia?",
"""En la **cédula general**, como renta no laboral, salvo que califique como ganancia ocasional.

**Por qué no es renta de capital.** El art. 335 del ET, numeral 2, limita la renta de capital a **intereses, rendimientos financieros, arrendamientos, regalías y explotación de la propiedad intelectual**. La **venta** del inmueble no está en esa lista.

**Por qué no es renta de trabajo.** No proviene de una relación laboral ni encaja en el art. 103.

**Entonces:** es **renta no laboral** por descarte (art. 335, numeral 3), que recoge todos los ingresos no clasificados en otra cédula, salvo dividendos y ganancias ocasionales.

**Ejemplo.**

1. Venta: $300.000.000
2. Costo fiscal del inmueble: $180.000.000
3. Renta líquida: **$120.000.000**

**La excepción de ganancia ocasional.** Si el inmueble cumple los requisitos de los arts. 300 y siguientes (por ejemplo, casa de habitación con más de dos años de posesión), podría tener otro tratamiento. Esos artículos **no forman parte de la fuente consultada**, así que conviene verificarlo.

**Y con la retención:** el art. 398 aplica el **1%** sobre la enajenación de activos fijos de personas naturales.""",
"ET-335", 2026, art="ET arts. 335, 336, 398 y 421",
computos=[300000000, 180000000, 120000000])

add("Tengo un negocio de ventas por catálogo. ¿Qué gastos puedo restar?",
"""Los que sean **imputables** a esa renta y cumplan los requisitos generales.

**La clasificación.** Si el negocio no está formalizado como sociedad, sus rentas son **no laborales** (art. 335, numeral 3): no encajan en trabajo, capital, pensiones ni dividendos.

**El art. 336, numeral 4** permite restar los costos y gastos que cumplan los requisitos generales de procedencia y sean **imputables a esas rentas específicas**.

**Ejemplo.**

1. Ventas: $120.000.000
2. Costo de la mercancía: $70.000.000
3. Gastos de envío: $8.000.000
4. Gastos de publicidad: $5.000.000
5. Renta líquida: $120.000.000 − $83.000.000 = **$37.000.000**

**Los soportes (art. 336-1):** factura electrónica de venta, comprobante de nómina electrónica o documentos equivalentes electrónicos.

**Y el tope indicativo.** Para rentas de trabajo con costos y gastos, el 60% de los ingresos brutos. Si se excede, hay que **informarlo** (art. 336-1), so pena de la sanción del art. 651.

**Ojo con el 1% de compras.** Si usa una factura como costo, **no** puede deducir además el 1% del numeral 5 (requisito 5.1).""",
"ET-336", 2026, art="ET arts. 335, 336 y 336-1",
computos=[120000000, 70000000, 8000000, 5000000, 83000000, 37000000,
          pct(120000000, 60)])

add("Mi esposo y yo declaramos por separado. ¿Podemos deducir el mismo dependiente?",
"""**No.** El art. 332 del ET impide imputar una misma deducción en más de una cédula, y el art. 330 prohíbe el doble beneficio.

**Aunque sean declaraciones distintas**, el principio es que un mismo dependiente no genera dos veces la deducción de 72 UVT.

**La regla del art. 336, numeral 3:** se pueden deducir **72 UVT por dependiente, hasta un máximo de 4 dependientes**, en adición al límite del 40%/1.340 UVT.

**Ejemplo con dos hijos.**

- Si los dos hijos se asignan a **una** declaración: 2 × 72 = 144 UVT = """ + conv(144) + """
- Si se reparten uno cada uno: 72 UVT cada declaración
- Lo que **no** se puede: que ambos padres deduzcan los dos hijos

**Ojo con la definición.** Quién es dependiente lo define el **parágrafo 2 del art. 387**. Y ese texto llegó **incompleto** en la fuente consultada (se corta en el numeral 1), así que conviene revisar la versión íntegra.

**Recomendación:** acuerden por escrito la asignación de dependientes entre las dos declaraciones.""",
"ET-336", 2026, art="ET arts. 330, 332, 336 y 387",
computos=[uvt(144, 2026), 144])

add("Tengo ingresos de $85.000.000 como asalariado. ¿Estoy obligado a declarar?",
"""**Muy probablemente sí**, por el tope del art. 592.

**El tope.** 1.400 UVT en 2026: """ + conv(1400) + """

**Su caso.** $85.000.000 supera los $73.324.000.

**El art. 593 no lo salva.** Ese artículo exige, para los asalariados:
1. que al menos el **80%** de los ingresos venga de relación laboral;
2. patrimonio bruto **hasta 4.500 UVT** (""" + conv(4500) + """);
3. no ser responsable de IVA.

Pero dice "**sin perjuicio** de lo dispuesto en el numeral 1 del artículo anterior": agrega requisitos, no elimina el tope de ingresos.

**La lectura prudente:** con ingresos por encima de 1.400 UVT, **declara**. Si no lo hace y la DIAN considera que estaba obligado, hay sanción por no declarar.

**Qué gana declarando.** Puede imputar las retenciones (art. 373), aplicar deducciones y, si le resulta saldo a favor, solicitarlo.

**Ojo:** los topes se miden con la UVT del **año gravable**, no con la del año en que declara.""",
"ET-592", 2026, art="ET arts. 592 y 593",
computos=[85000000, uvt(1400, 2026), uvt(4500, 2026)])

add("¿El patrimonio bruto incluye la casa donde vivo y el carro?",
"""**Sí, en principio.** El art. 592 del ET habla de "**patrimonio bruto**" sin excluir la vivienda ni el vehículo.

**Qué es patrimonio bruto.** El conjunto de bienes y derechos del contribuyente, sin restar deudas. El artículo **no lo define** en el texto consultado, pero lo usa como tope: **4.500 UVT** al último día del año gravable.

**En pesos de 2026:** """ + conv(4500) + """

**Ejemplo.** Persona con:

| Bien | Valor |
|---|---|
| Casa de habitación | $180.000.000 |
| Carro | $45.000.000 |
| Cuenta de ahorros | $15.000.000 |
| **Patrimonio bruto** | **$240.000.000** |

Como $240.000.000 **supera** $235.683.000, queda por encima del tope.

**Ojo con el momento de medición.** Se mide **al último día del año o período gravable**, no como promedio ni al momento de la consulta.

**Y con las deudas.** El tope es de patrimonio **bruto**: las deudas no se restan. Una hipoteca alta no reduce el patrimonio para este cálculo.

**Advertencia:** la definición detallada de patrimonio bruto está en normas que **no forman parte de la fuente consultada**.""",
"ET-592", 2026, art="ET arts. 592 y 593",
computos=[uvt(4500, 2026), 180000000, 45000000, 15000000, 240000000])

add("Gano $4.000.000 al mes como empleado. ¿Tengo que declarar?",
"""**Con esas cifras, probablemente no**, pero hay que revisar las tres pruebas.

**Ingreso anual:** $4.000.000 × 12 = $48.000.000 (más prima y cesantías).

**Prueba 1 — art. 592, numeral 1:**
- ingresos brutos bajo 1.400 UVT (""" + conv(1400) + """) ✓
- patrimonio bruto hasta 4.500 UVT ✓ (si no tiene bienes de alto valor)
- no responsable de IVA ✓

**Prueba 2 — art. 593 (asalariados):** 80% de ingresos laborales, patrimonio hasta 4.500 UVT, no responsable de IVA.

**Prueba 3 — art. 594-3:** consumos con tarjeta, compras y consignaciones, **cada uno** hasta 1.400 UVT (""" + conv(1400) + """).

**El riesgo está en la prueba 3.** Una persona que gana $48.000.000 pero compra $80.000.000 con tarjeta de crédito **supera** el tope y queda obligada.

**Ejemplo.** Con ingresos de $48.000.000, patrimonio de $120.000.000, consumos con tarjeta de $30.000.000 y consignaciones de $40.000.000: **no declara**.

**Ojo:** si recibe otros ingresos (arriendos, honorarios), la proporción del 80% del art. 593 puede romperse.""",
"ET-592", 2026, art="ET arts. 592, 593 y 594-3",
computos=[4000000, 48000000, uvt(1400, 2026), uvt(4500, 2026),
          80000000, 120000000, 30000000])

add("Recibí una herencia. ¿Paga impuesto de renta?",
"""**La fuente consultada no regula las herencias**, así que no puedo darle la regla completa.

**Lo que sí está en el material:**
- el art. 335, numeral 3, excluye de las rentas no laborales "los **dividendos** y las **ganancias ocasionales**";
- el art. 342 incluye en la cédula de dividendos los ingresos de **sucesiones ilíquidas** de causantes residentes;
- el art. 415 fija retención del **10%** para ganancias ocasionales.

**Lo que no está:** el tratamiento de las **asignaciones por causa de muerte** como ganancia ocasional o como ingreso no constitutivo. Esos artículos (arts. 300 y siguientes) **no forman parte de la fuente consultada**.

**Qué puedo decirle con certeza:** la herencia **no es renta de trabajo, de capital ni no laboral** por su naturaleza; el sistema la trata por fuera de la cédula general, y las ganancias ocasionales tienen retención del 10% (art. 415).

**Qué no puedo decirle:** si está exenta, si tiene tarifa propia y cuál es la base.

**Recomendación:** para una herencia, consulte la versión oficial de los arts. 300 y siguientes antes de declarar. Es un tema donde improvisar sale caro.""",
"ET-415", 2026, art="ET arts. 300, 335, 342 y 415")

add("¿Puedo restar el arriendo que pago de mi vivienda?",
"""**No con las normas de la fuente consultada.** No hay una deducción por el arriendo que usted paga.

**Qué sí existe en el art. 387:** la deducción por **intereses o corrección monetaria** de préstamos para **adquisición de vivienda**, y los pagos por salud y dependientes. Nada sobre arrendamiento pagado.

**Ejemplo.** Persona que paga $2.000.000 mensuales de arriendo:

1. Ese pago **no** reduce la base de renta
2. No hay norma en la fuente que lo permita
3. Tampoco reduce la base de retención

**Lo que sí puede restar** (art. 387 y 388):
- aportes obligatorios a salud y pensión;
- pagos por salud hasta **16 UVT** mensuales;
- dependientes: 10% de los ingresos brutos del mes, máximo **32 UVT**;
- intereses de vivienda, en la forma que indique el reglamento.

**Ojo con la asimetría.** Si usted **recibe** arriendo, ese ingreso es renta de capital y sí puede restar los gastos imputables (art. 336, numeral 4). Pero si lo **paga**, no tiene deducción.

**Y con las deducciones del art. 336:** el numeral 5 permite deducir el **1% de las adquisiciones** con factura electrónica, sin relación de causalidad. Ese es un camino distinto, y tiene tope de 240 UVT.""",
"ET-387", 2026, art="ET arts. 336, 387 y 388",
computos=[2000000, uvt(16, 2026), uvt(32, 2026), uvt(240, 2026)])

add("Tengo una tienda y no llevo contabilidad. ¿Cómo declaro?",
"""Con los **ingresos y gastos soportados**, sin contabilidad formal, pero con las mismas reglas.

**La clasificación.** Las rentas de la tienda son **no laborales** (art. 335, numeral 3), salvo que encajen en otra cédula.

**El art. 336, numeral 4** permite restar los costos y gastos que cumplan los requisitos generales y sean imputables a esas rentas.

**Ejemplo.**

1. Ventas del año: $150.000.000
2. Compras de mercancía: $95.000.000
3. Arriendo del local: $18.000.000
4. Servicios públicos: $4.000.000
5. Renta líquida: $150.000.000 − $117.000.000 = **$33.000.000**

**Los soportes que exige el sistema (art. 336-1):**
- factura electrónica de venta;
- comprobante de nómina electrónica;
- documentos equivalentes electrónicos.

**Y el control.** El art. 334 faculta a la DIAN para adelantar **programas de fiscalización** sobre los costos y gastos.

**Ojo con el tope indicativo del 60%.** Si sus gastos superan el 60% de los ingresos brutos, debe **informarlo** expresamente en la declaración (art. 336-1), so pena de la sanción del art. 651.

**Y con el 1% de compras:** si la mercancía ya va como costo, no puede deducir además el 1% (requisito 5.1).""",
"ET-336", 2026, art="ET arts. 334, 335, 336 y 336-1",
computos=[150000000, 95000000, 18000000, 4000000, 117000000, 33000000,
          pct(150000000, 60)])

add("¿Qué pasa si declaro renta y me sale saldo a favor?",
"""Queda un saldo a favor, que se puede compensar o solicitar en devolución.

**Cómo se produce.** El art. 373 del ET permite deducir del total del impuesto el valor retenido. Si las retenciones superan el impuesto, la diferencia es saldo a favor.

**Ejemplo.**

1. Impuesto determinado: $8.000.000
2. Retenciones del año: $11.500.000
3. Saldo a favor: **$3.500.000**

**Cómo se recupera.** Según el régimen de compensación o devolución. Ese procedimiento **no está en la fuente consultada**, así que aquí solo se identifica el saldo.

**Y hay un caso especial en IVA** que sí está en la fuente: el parágrafo del art. 485 permite solicitar en compensación o devolución los saldos a favor por excesos de descontables **por diferencia de tarifa**, una vez presentada la declaración de renta del período en que se generaron.

**Ojo:** el saldo a favor no se devuelve automáticamente. Hay que solicitarlo, y la DIAN puede verificarlo antes.

**Y con las retenciones no imputadas:** si no las incluye en la declaración, se pierden: no hay arrastre.""",
"ET-373", 2026, art="ET arts. 373 y 485",
computos=[8000000, 11500000, 3500000])

add("Me retuvieron en el exterior sobre un ingreso colombiano. ¿Puedo acreditarlo?",
"""**La fuente consultada no regula ese crédito**, así que no puedo darle la regla.

**Lo que sí está en el material:**
- el art. 373 permite deducir del impuesto **el valor que le haya sido retenido**;
- el art. 374 acredita lo retenido **en la liquidación oficial** con base en el certificado del retenedor;
- el art. 254 y siguientes (crédito por impuestos pagados en el exterior) **no forman parte de la fuente consultada**.

**Qué implica.** El art. 373 está pensado para retenciones **practicadas en Colombia** por agentes locales, acreditadas con el certificado del art. 381.

**Ejemplo.** Ingreso de fuente colombiana sobre el que le retuvieron en otro país:

1. Esa retención **no** está documentada con un certificado colombiano
2. El mecanismo de crédito existe, pero en normas que no tengo
3. No puedo decirle el límite ni la forma de cálculo

**Recomendación:** consulte la versión oficial de los arts. 254 y siguientes. Es un tema con reglas de tope y reciprocidad que no están en el material entregado.

**Ojo:** no confunda esto con la retención que **usted** practica a un extranjero (arts. 406 y 408). Esa sí está regulada aquí.""",
"ET-373", 2026, art="ET arts. 254, 373, 374 y 381")

add("¿Los aportes a salud que pago como independiente reducen mi renta?",
"""**Sí, como deducción de la cédula general.**

El art. 336 del ET, numeral 3, permite restar las **rentas exentas y deducciones especiales** imputables a la cédula general, con los topes del **40%** y **1.340 UVT**.

Los aportes obligatorios a salud y pensión son una de esas deducciones.

**Ejemplo.**

1. Honorarios: $120.000.000
2. Aportes obligatorios: $14.400.000
3. Base antes del 25%: $105.600.000
4. Renta exenta del 25%: 25% de $120.000.000 = $30.000.000
5. Total deducciones y exentas: $14.400.000 + $30.000.000 = $44.400.000
6. Tope del 40% de $105.600.000 = $42.240.000
7. **Límite aplicable: $42.240.000** (el 40% muerde)
8. Renta líquida: $105.600.000 − $42.240.000 = **$63.360.000**

**Fíjese en el detalle del paso 6.** El 40% se calcula sobre el resultado después de restar los no constitutivos, no sobre el ingreso bruto.

**Ojo con la doble vía.** Si opta por restar **gastos** en vez del 25% (art. 336, numeral 4), los aportes se siguen restando aparte: son deducciones del numeral 3, no costos del numeral 4.""",
"ET-336", 2026, art="ET arts. 336 y 388",
computos=[120000000, 14400000, 105600000, pct(120000000, 25),
          44400000, pct(105600000, 40), 63360000])

add("¿La prima de servicios y la cesantía se suman para el 25% exento?",
"""**La prima sí; la cesantía no.**

**La prima de servicios.** El art. 206 del ET no la excluye de los "pagos laborales". Y el art. 385 la saca del **procedimiento 1 de retención**, pero eso es una regla de cálculo mensual, no una exención. En la declaración, la prima **suma** a los pagos laborales.

**La cesantía.** El parágrafo 2 del art. 206 lo dice expresamente: la exención del **numeral 10** (el 25%) **no se otorgará sobre las cesantías**.

**Ejemplo.**

1. Salario: $60.000.000
2. Prima: $5.000.000
3. Cesantía: $5.000.000

**Base del 25%:** $60.000.000 + $5.000.000 = **$65.000.000** (sin la cesantía)
**Exención:** 25% de $65.000.000 = **$16.250.000**

**Y la cesantía tiene su propia exención** en el numeral 4, con la tabla de 350 UVT. En 2026 el umbral es """ + conv(350) + """ de ingreso mensual promedio.

**Ojo con el doble beneficio.** La cesantía no puede ir por el numeral 4 **y** por el numeral 10: el parágrafo 2 lo prohíbe.

**Y el parágrafo 2 agrega:** la exención del 25% tampoco se otorga sobre ingresos ya excluidos por otra norma ni sobre la parte gravable de las pensiones.""",
"ET-206", 2026, art="ET arts. 206 y 385",
computos=[60000000, 5000000, 65000000, pct(65000000, 25), uvt(350, 2026)])

add("Tengo un CDT y acciones. ¿Cómo declaro esos rendimientos?",
"""Ambos son **renta de capital**, en la cédula general.

El art. 335 del ET, numeral 2, incluye en renta de capital los **intereses y rendimientos financieros**.

**Ejemplo.**

1. Rendimientos del CDT: $6.000.000
2. Dividendos de acciones: $20.000.000

**Ojo: no van a la misma parte.**
- los **rendimientos del CDT** son renta de capital (cédula general);
- los **dividendos** van a la cédula de **dividendos** (art. 342), con sus dos subcédulas (art. 343) y **sin costos ni deducciones** (art. 330).

**Cálculo.**

1. Cédula general: $6.000.000 (renta de capital), con los gastos imputables que apliquen
2. Cédula de dividendos: $20.000.000
3. Renta líquida gravable: suma de ambas (art. 331)

**Y con la retención:** los rendimientos del CDT tienen retención (art. 395, o el **4%** del art. 397-1 si el título es de entidad vigilada o deuda pública a 5 años o más). Los dividendos tienen la suya (arts. 390, 391 y el parágrafo del 242).

**Ojo:** los dividendos no admiten restar el costo de las acciones ni las comisiones de bolsa. Es una de las diferencias prácticas más importantes entre las dos cédulas.""",
"ET-335", 2026, art="ET arts. 330, 331, 335, 342 y 397-1",
computos=[6000000, 20000000, 242])

add("¿Puedo restar los gastos de mi carro si lo uso para trabajar?",
"""**Depende de si tiene rentas que admitan costos y de si puede probar el uso.**

**Si es asalariado puro:** no. Las rentas de trabajo con relación laboral **no admiten costos ni gastos** (art. 336, numeral 4, los limita a rentas no laborales, de capital y de trabajo sin relación laboral).

**Si es independiente o tiene rentas no laborales:** sí, si el gasto es **imputable** a esa renta y cumple los requisitos generales (art. 336, numeral 4).

**Ejemplo.** Consultor independiente con honorarios de $100.000.000:

1. Gastos del carro usados en la actividad: $12.000.000
2. Si opta por **gastos**: base $88.000.000
3. Si opta por el **25%**: $25.000.000 de exención, base $75.000.000

En este caso conviene el 25%. Pero si los gastos del carro y otros sumaran $30.000.000, convendría la opción de gastos.

**Ojo con la prueba.** El art. 334 faculta a la DIAN para fiscalizar costos y gastos, y el art. 336-1 exige soportes electrónicos. Un carro usado "a veces" para trabajar necesita un criterio de imputación defendible.

**Y con la proporción.** Si el carro se usa también para fines personales, hay que imputar solo la parte laboral.""",
"ET-336", 2026, art="ET arts. 334, 336 y 336-1",
computos=[100000000, 12000000, 88000000, pct(100000000, 25), 75000000, 30000000])

add("¿Qué pasa si no declaro y la DIAN me requiere?",
"""Queda obligado a declarar igual, con sanciones e intereses.

**La obligación no desaparece.** El art. 592 del ET define quién **no** está obligado; si usted no encaja en esas excepciones, debe declarar aunque no haya sido requerido.

**Qué puede pasar:**
1. requerimiento de la DIAN;
2. **sanción por no declarar**;
3. **intereses de mora** sobre el impuesto;
4. en casos extremos, la declaración de oficio.

**Ejemplo.** Persona con ingresos de $100.000.000 que no declaró:

1. Supera el tope de 1.400 UVT (""" + conv(1400) + """)
2. Estaba obligada
3. La sanción se calcula sobre el impuesto o sobre los ingresos, según el caso

**Ojo con el régimen sancionatorio.** Los arts. 641 y siguientes **no forman parte de la fuente consultada**, así que no puedo darle el porcentaje de la sanción.

**Lo que sí puedo decirle:** declarar tarde es mejor que no declarar. La sanción por no declarar suele ser mayor que la de corrección, y los intereses corren igual.

**Y con la prueba del 80%:** si es asalariado, conserve los certificados de retención (art. 378, parágrafo 1) para acreditar su situación.""",
"ET-592", 2026, art="ET arts. 378, 592, 593 y 641",
computos=[100000000, uvt(1400, 2026)])

add("Soy extranjero y trabajé 8 meses en Colombia. ¿Debo declarar?",
"""**Depende de su residencia fiscal y de si toda su renta fue retenida.**

**Si es extranjero sin residencia** y **toda** su renta en Colombia estuvo sometida a las retenciones de los **arts. 407 a 411**, y se le practicaron: el numeral 2 del art. 592 lo exceptúa de declarar.

**Si tiene residencia fiscal en Colombia:** aplican las reglas generales (arts. 592 y 593), sin esa excepción.

**Ejemplo.** Extranjero sin residencia, con ingresos de $60.000.000 por servicios, todos sujetos a retención del art. 408:

1. Toda la renta fue retenida ✓
2. La retención se practicó ✓
3. **No está obligado a declarar**

**Pero si tuvo un ingreso no cubierto** por esos artículos (por ejemplo, un arriendo), la excepción se rompe.

**Ojo con la residencia.** Las reglas para determinarla (permanencia, domicilio) **no forman parte de la fuente consultada**. Y de ellas depende todo el análisis.

**Y con la retención:** el art. 406 obliga a retener sobre rentas de fuente nacional pagadas a extranjeros sin domicilio.""",
"ET-592", 2026, art="ET arts. 406, 407, 408 y 592",
computos=[60000000])

add("¿Los ingresos de mi cónyuge se suman a los míos?",
"""**No.** Cada persona natural declara por separado sus propios ingresos.

**La lógica.** El art. 330 del ET habla de la depuración **por cédulas del contribuyente**, y el art. 329 del impuesto de **las personas naturales residentes**. No existe una declaración conjunta de cónyuges en el esquema de la fuente consultada.

**Ejemplo.**

- Usted: salario de $80.000.000
- Su cónyuge: honorarios de $50.000.000

Cada uno declara lo suyo. **No se suman** para determinar la renta líquida gravable.

**Dónde sí se cruzan:**
- **dependientes** (art. 336, numeral 3): un mismo dependiente no puede deducirse en dos declaraciones (art. 332);
- **patrimonio**: cada uno mide el suyo contra el tope de 4.500 UVT;
- **bienes en común**: hay que definir la titularidad.

**Ojo con la planeación.** Repartir ingresos entre cónyuges para bajar la tarifa es un tema sensible: si el ingreso es de uno solo, no se puede "asignar" al otro sin sustento.

**Y con las deducciones compartidas:** los gastos de un bien común deben imputarse a quien declare la renta correspondiente.""",
"ET-329", 2026, art="ET arts. 329, 330, 332 y 336",
computos=[80000000, 50000000])

add("¿Debo declarar si solo tengo rentas exentas?",
"""**Depende de los topes, no de que la renta esté exenta.**

El art. 592 del ET mide **ingresos brutos** y **patrimonio**, no renta líquida. Un ingreso exento sigue siendo ingreso bruto.

**Ejemplo.** Pensionado con pensión de $600.000.000 al año, exenta por el numeral 5 del art. 206:

1. La pensión está exenta en su mayor parte
2. Pero los **ingresos brutos** son $600.000.000
3. Superan el tope de 1.400 UVT (""" + conv(1400) + """)
4. **Debe declarar**, aunque el impuesto resultante sea bajo o cero

**Qué gana declarando.** Puede acreditar la exención y dejar constancia de su situación.

**Ojo con el art. 593.** Para asalariados y pensionados, el parágrafo 3 incorpora las pensiones dentro de los ingresos de la relación laboral, y el requisito es el 80%. Pero el tope de ingresos del art. 592 sigue aplicando.

**Y con el resultado.** Una declaración con renta exenta puede arrojar cero impuesto. Eso no la hace innecesaria: la obligación nace de los topes.

**Advertencia:** si está obligado y no declara, la sanción aplica aunque no hubiera impuesto a cargo.""",
"ET-592", 2026, art="ET arts. 206, 592 y 593",
computos=[600000000, uvt(1400, 2026)])

add("¿Puedo declarar como costo la mercancía que se me dañó?",
"""**Sí, con condiciones y con efecto en el IVA.**

**En renta.** El art. 336 del ET, numeral 4, permite restar los costos y gastos imputables a las rentas no laborales y de capital, si cumplen los requisitos generales.

**En IVA hay una regla específica.** El parágrafo del art. 486 del ET: hay lugar al **ajuste de los impuestos descontables** en caso de **pérdidas, hurto o castigo de inventario**, **salvo** que el contribuyente demuestre que el bien es de **fácil destrucción o pérdida** y que la pérdida **no excede del 3%** del valor de la suma del inventario inicial más las compras.

**Ejemplo.** Inventario inicial de $100.000.000 y compras de $200.000.000:

1. Suma: $300.000.000
2. 3% = **$9.000.000**
3. Si la pérdida es de $6.000.000 y el bien es de fácil destrucción: **no hay ajuste del IVA descontable**
4. Si la pérdida es de $15.000.000: hay que ajustar

**Ojo con el doble efecto.** La pérdida afecta la renta (costo) y el IVA descontable (ajuste). Son dos cálculos.

**Y con la prueba.** Tanto el art. 334 (fiscalización) como el 486 (parágrafo) exigen poder demostrar la naturaleza y el monto de la pérdida.""",
"ET-336", 2026, art="ET arts. 334, 336 y 486",
computos=[100000000, 200000000, 300000000, pct(300000000, 3),
          6000000, 15000000, 486])

add("Trabajé medio año en Colombia y medio año en el exterior. ¿Cómo declaro?",
"""Solo declara lo de **fuente colombiana**, y la residencia define el alcance.

**Si es residente fiscal en Colombia:** declara sus rentas **mundiales**, incluidas las del exterior. Las reglas de residencia **no forman parte de la fuente consultada**, así que hay que verificarlas.

**Si no es residente:** declara solo las rentas de **fuente nacional** (art. 406 y ss. para los pagos que le hagan).

**Ejemplo.** Residente que trabajó 6 meses en Colombia ($60.000.000) y 6 en el exterior ($80.000.000):

1. Como residente, declara los **$140.000.000**
2. La renta del exterior entra a la cédula general (renta de trabajo)
3. Puede haber crédito por impuestos pagados en el exterior, en normas que **no están en la fuente**

**Ojo con el art. 418.** Ese artículo exceptúa de retención los pagos que **no correspondan a rentas de fuente nacional**. Es la cara opuesta: lo que no es de fuente nacional no se retiene, pero si usted es residente, igual lo declara.

**Y con la doble tributación.** El mecanismo de crédito existe (arts. 254 y siguientes), pero no está en el material entregado.""",
"ET-406", 2026, art="ET arts. 254, 406 y 418",
computos=[60000000, 80000000, 140000000])

add("¿El dinero que me prestaron y devolví es ingreso?",
"""**No.** Un préstamo no es ingreso: es una obligación que se devuelve.

**Por qué.** El ingreso supone un incremento patrimonial. Un préstamo aumenta el activo (el dinero recibido) pero también el pasivo (la deuda), sin enriquecimiento.

**Qué sí es ingreso:** los **intereses** que pague o reciba. El art. 395 del ET los incluye entre los rendimientos financieros sujetos a retención.

**Ejemplo.**

1. Préstamo recibido: $50.000.000 → **no es ingreso**
2. Intereses pagados: $4.000.000 → **son rendimiento financiero** para quien los recibe
3. Devolución de los $50.000.000 → **no es ingreso**

**Ojo con la retención.** Si usted **paga** intereses y es agente por ese concepto (persona jurídica, o persona natural comerciante con más de 30.000 UVT), debe retener sobre el componente de intereses.

**Y con la prueba.** Si la DIAN ve un ingreso de $50.000.000 en su cuenta, la defensa es acreditar el préstamo: contrato, desembolso y devolución. Sin soportes, se presume ingreso.""",
"ET-395", 2026, art="ET arts. 368-2 y 395",
computos=[50000000, 4000000])

add("¿Puedo deducir los regalos de fin de año a clientes?",
"""**En principio no como gasto, y ojo con el IVA.**

**En renta.** El art. 336 del ET, numeral 4, exige que los costos y gastos cumplan los requisitos generales y sean **imputables** a la renta. Un regalo a clientes es difícil de sostener como gasto necesario, salvo que se acredite el vínculo comercial y la costumbre.

**En IVA hay un problema mayor.** El art. 421 del ET, literal a), considera **venta** toda transferencia de dominio **a título gratuito**. Un regalo es exactamente eso: entrega sin contraprestación.

**Ejemplo.** 100 regalos de $50.000 cada uno:

1. Valor total: $5.000.000
2. Se considera venta (art. 421, literal a)
3. Base: valor comercial (art. 463)
4. IVA al 19% (art. 468, 2026): **$950.000**

**Ojo con la retención.** Si el regalo se entrega a una persona natural, hay que analizar si constituye ingreso para ella y si genera retención.

**Y con la salida.** Si el regalo es publicidad con el logo de la empresa y se entrega en el marco de una campaña, la calificación puede cambiar. Pero la entrega gratuita de bienes, por regla, se trata como venta para IVA.""",
"ET-336", 2026, art="ET arts. 336, 421, 463 y 468",
computos=[50000, 100, 5000000, pct(5000000, 19), 300])

add("¿Los viáticos que pago a mis empleados son ingreso para ellos?",
"""**Depende de si son reembolso de gastos o un pago adicional.**

**Reembolso de gastos:** si el empleado gasta en nombre de la empresa y se le reembolsa lo mismo, no hay ingreso: no hubo enriquecimiento.

**Pago adicional:** si se entrega una suma fija por encima del gasto, esa diferencia es ingreso laboral.

**Lo que dice la fuente.** El art. 387-1 del ET regula un caso análogo: los pagos por **alimentación** a favor de terceros no constituyen ingreso para el trabajador **si su salario no excede 310 UVT** (""" + conv(310) + """ en 2026), y el exceso sobre **41 UVT** (""" + conv(41) + """) en el mes **sí** es ingreso.

**Ejemplo.** Empleado con viáticos de $3.000.000 y gastos comprobados de $2.200.000:

1. Reembolso: $2.200.000 → no es ingreso
2. Excedente: $800.000 → ingreso laboral
3. Sobre ese excedente se aplica la retención correspondiente

**Ojo con la prueba.** Sin facturas de los gastos, todo el viático puede tratarse como ingreso.

**Y con el IVA:** si los gastos los paga la empresa directamente y las facturas salen a su nombre, el IVA puede ser descontable según el art. 485.""",
"ET-387-1", 2026, art="ET arts. 387, 387-1 y 485",
computos=[uvt(310, 2026), uvt(41, 2026), 3000000, 2200000, 800000])

add("¿Puedo restar la pérdida de un negocio que cerré?",
"""**Sí, dentro de la cédula correspondiente y con los límites vigentes.**

El art. 330 del ET: las **pérdidas incurridas dentro de una cédula solo podrán ser compensadas contra las rentas de la misma cédula**, en los siguientes períodos gravables, teniendo en cuenta los límites y porcentajes de compensación establecidos en las normas vigentes.

**Ejemplo.** Negocio cerrado en 2025 con pérdida de $40.000.000, y en 2026 tiene arriendos por $50.000.000:

1. La pérdida es de la cédula general (renta no laboral)
2. Los arriendos también son de la cédula general (renta de capital)
3. Se compensan: $50.000.000 − $40.000.000 = **$10.000.000**

**Lo que no se puede.** Compensar esa pérdida contra rentas de **pensiones** o de **dividendos**.

**El parágrafo transitorio.** Las pérdidas declaradas en períodos anteriores a **2019** únicamente podían imputarse contra la **cédula general**.

**Ojo con los límites.** El artículo remite a "límites y porcentajes de compensación" de otras normas que **no están en la fuente**. Aquí se explica el principio de la cédula, no el porcentaje.

**Y con la prueba.** La pérdida debe estar **declarada** para poder compensarse.""",
"ET-330", 2026, computos=[40000000, 50000000, 10000000])

add("Me pagaron por un trabajo en 2025 pero lo terminé en 2026. ¿En qué año declaro?",
"""**En el año en que se causó el ingreso**, y eso depende del régimen aplicable.

**La fuente consultada no regula el sistema de causación de renta** (arts. 27 y siguientes), así que no puedo darle la regla completa.

**Lo que sí está en el material:**
- el art. 373 permite imputar la retención **del año en que se practicó**;
- el art. 374 acredita lo retenido en la liquidación del **correspondiente año gravable**;
- el art. 484-1, en IVA, permite imputar la retención de IVA en el período de la retención o en los **dos siguientes**.

**Qué implica.** Si le retuvieron en 2025, esa retención se imputa en la declaración de **2025**, aunque el trabajo haya terminado en 2026.

**Ejemplo.** Servicio terminado en enero de 2026, facturado y pagado en diciembre de 2025 con retención:

1. La retención es de 2025
2. Se imputa en la declaración de 2025 (art. 373)
3. El ingreso se reconoce según las reglas de causación, que no tengo

**Recomendación:** revise los arts. 27 y siguientes en la versión oficial. Es un tema donde el año equivocado genera correcciones costosas.""",
"ET-373", 2026, art="ET arts. 27, 373, 374 y 484-1")

add("¿Qué pasa si mi empleador reporta un pago distinto al que me hizo?",
"""Hay una inconsistencia entre el certificado y su declaración.

**El art. 379 del ET** exige que el certificado incluya "el valor de los pagos o abonos efectuados a favor o por cuenta del asalariado". Si ese valor no coincide con la realidad, el certificado está mal.

**Consecuencias:**
1. su declaración (o su certificado, si es no declarante) no cuadra con lo reportado;
2. la DIAN puede detectar la diferencia por cruce de información;
3. la carga de aclarar recae primero en usted.

**Ejemplo.** Certificado que reporta $80.000.000 cuando el salario fue $60.000.000:

1. Solicite por escrito la corrección al empleador
2. Conserve los desprendibles de nómina
3. Si el empleador no corrige, documente la diferencia ante la DIAN

**Ojo con el art. 594.** Para el asalariado no declarante, el certificado **reemplaza la declaración**. Un certificado inflado puede hacerlo aparecer con más ingresos de los reales, y uno deflado con menos.

**Y con la retención.** Si el certificado reporta retenciones distintas a las practicadas, la acreditación del art. 374 queda afectada.""",
"ET-379", 2026, art="ET arts. 374, 379 y 594",
computos=[80000000, 60000000])

add("¿Los ingresos de una tienda virtual se declaran distinto?",
"""**No por el canal: por la naturaleza del ingreso.**

El art. 335 del ET clasifica por **tipo de renta**, no por medio de venta. Una tienda virtual que vende bienes genera **rentas no laborales** (numeral 3), igual que una tienda física.

**Ejemplo.**

1. Ventas: $200.000.000
2. Costo de mercancía: $120.000.000
3. Comisiones de la plataforma: $8.000.000
4. Publicidad: $6.000.000
5. Renta líquida: $200.000.000 − $134.000.000 = **$66.000.000**

**Un detalle que sí cambia:** el art. 401-4 del ET exceptúa de retención de renta los pagos a **personas naturales no responsables de IVA** por actividades ordinarias a través de **proveedores de servicios de pago, agregadores, entidades adquirentes o pagadoras**.

**Ejemplo.** Si la plataforma le consigna y usted es persona natural no responsable de IVA: esos pagos **no llevan retención** por renta.

**Ojo:** si usted **es** responsable de IVA, la excepción no aplica.

**Y con los soportes.** Las facturas electrónicas de las compras y los extractos de la plataforma son el soporte del art. 336-1.

**Cuidado:** si no declara esos ingresos, la plataforma reporta los pagos y el cruce es inmediato.""",
"ET-335", 2026, art="ET arts. 335, 336-1 y 401-4",
computos=[200000000, 120000000, 8000000, 6000000, 134000000, 66000000])

add("¿Puedo aplicar la deducción del 1% sobre compras que ya usé como IVA descontable?",
"""**No.** El requisito 5.1 del art. 336 del ET lo prohíbe.

Ese requisito exige que la adquisición **no haya sido solicitada como**:
- costo o deducción en renta;
- **impuesto descontable en el impuesto sobre las ventas -IVA-**;
- ingreso no constitutivo de renta ni ganancia ocasional;
- renta exenta;
- descuento tributario;
- u otro tipo de beneficio o crédito fiscal.

**Ejemplo.** Compra de $50.000.000 con IVA de $9.500.000:

| Uso | ¿Aplica el 1%? |
|---|---|
| IVA llevado como descontable | **No** |
| Compra llevada como costo | **No** |
| Compra sin otro beneficio | **Sí**: $500.000 |

**La lógica.** Es un beneficio **residual**: aplica cuando la compra no se usó por ninguna otra vía. Si ya aprovechó el IVA descontable o el costo, no hay doble premio.

**Ojo con la elección.** A veces conviene renunciar al 1% para usar el IVA descontable, o al revés. Depende del monto: el 1% de una compra grande puede superar el IVA descontable, pero el IVA es un crédito directo contra el impuesto.

**Y con el tope.** La deducción del 1% tiene tope de **240 UVT** al año (""" + conv(240) + """), no genera pérdidas y no cuenta para el 40%.""",
"ET-336", 2026, art="ET arts. 336 y 485",
computos=[50000000, pct(50000000, 19), pct(50000000, 1), uvt(240, 2026)])

add("¿Qué pasa si tengo dos empleos al mismo tiempo?",
"""Cada empleador retiene por separado, y eso puede generar un saldo a pagar.

**Por qué.** Cada empleador aplica la tabla del art. 383 a **lo que él paga**, sin conocer el otro salario. El resultado suele ser una retención menor que la que correspondería al ingreso total.

**Ejemplo.** Dos salarios de $60.000.000 cada uno:

1. Cada empleador retiene como si el ingreso anual fuera $60.000.000
2. El ingreso real es $120.000.000
3. Al declarar, la tarifa del art. 241 se aplica al total
4. Probablemente resulte **saldo a pagar**

**Cómo se corrige.**
1. declarar sumando ambos ingresos (art. 335);
2. imputar todas las retenciones (art. 373);
3. pagar la diferencia.

**Ojo con el art. 383, parágrafo 3.** Usted puede **solicitar por escrito** a un empleador una tarifa de retención **superior**, para acercarse al impuesto real. Aplica desde el mes siguiente a la solicitud.

**Y con el 80% del art. 593:** los dos salarios siguen siendo ingresos laborales, así que la proporción se mantiene.""",
"ET-383", 2026, art="ET arts. 241, 335, 373, 383 y 593",
computos=[60000000, 120000000])

add("¿Los honorarios que recibo de una entidad pública tienen alguna particularidad?",
"""**Sí: la retención la practica la entidad y usted no la controla.**

**La entidad es agente** por el art. 368 (entidades de derecho público) y por el art. 437-2, numeral 1 (para IVA).

**La tarifa de renta** depende del concepto: si son honorarios, el **10%** para no obligados a declarar (art. 392); si está obligado a declarar, la que señale el Gobierno.

**Ejemplo.** Honorarios de $30.000.000 a un no obligado:

1. Retención de renta: $30.000.000 × 10% = **$3.000.000**
2. Si hay IVA, retención de IVA sobre el impuesto (art. 437-1)

**La particularidad práctica:** las entidades públicas suelen retener **antes de pagar** y expedir el certificado del art. 381. Si no lo recibe, reclámelo: sin certificado no puede acreditar la retención (art. 374).

**Ojo con el art. 401, parágrafo:** para **inmuebles** comprados por personas jurídicas, incluida una entidad pública, la retención es **requisito previo** de la escritura, con recibo oficial.

**Y con la declaración:** usted declara el ingreso completo e imputa la retención. El saldo a pagar se reduce en ese monto.""",
"ET-392", 2026, art="ET arts. 368, 374, 381, 392, 401 y 437-2",
computos=[30000000, pct(30000000, 10)])

add("¿Puedo deducir el arriendo de la oficina donde trabajo como independiente?",
"""**Sí, si opta por la vía de gastos y el arriendo es imputable a su actividad.**

El art. 336 del ET, numeral 4: en rentas no laborales y de capital se pueden restar los costos y gastos que cumplan los requisitos generales y sean **imputables a esas rentas específicas**.

**Pero recuerde la elección.** Para rentas de trabajo sin relación laboral, hay que **optar** entre gastos o la renta exenta del 25% del art. 206.

**Ejemplo.** Honorarios de $120.000.000 y arriendo de oficina de $24.000.000:

**Opción A — gastos:**
1. Base: $120.000.000 − $24.000.000 = **$96.000.000**

**Opción B — 25% exento:**
1. 25% de $120.000.000 = $30.000.000
2. Tope: 790 UVT = """ + conv(790) + """
3. Base: $120.000.000 − $30.000.000 = **$90.000.000**

**Aquí conviene la opción B** ($90.000.000 frente a $96.000.000).

**El punto de equilibrio:** la opción A gana cuando los gastos superan la exención efectiva. Con el tope de 790 UVT, eso ocurre por encima de $41.375.000 de gastos.

**Ojo con el IVA del arriendo.** Si el arrendador es responsable de IVA, ese IVA puede ser descontable si la oficina se destina a operaciones gravadas (art. 485).""",
"ET-336", 2026, art="ET arts. 206, 336 y 485",
computos=[120000000, 24000000, 96000000, pct(120000000, 25),
          uvt(790, 2026), 90000000, 41375000])

add("¿Cómo se declara un ingreso que recibí en efectivo y no facturé?",
"""Se declara igual: la obligación no depende de la factura.

**En renta.** El ingreso existe desde que se recibe o se causa, según las reglas aplicables. El art. 335 del ET lo ubica en la cédula que corresponda.

**En IVA.** El art. 511 obliga a los responsables a entregar factura **por todas las operaciones**. No facturar es una infracción, no una exclusión.

**Y hay una consecuencia específica:** el art. 453 del ET dispone que, cuando se establece la **inexistencia de factura**, se considera como valor de la operación el **corriente en plaza**, salvo prueba en contrario.

**Ejemplo.** Venta de $10.000.000 sin factura, con valor de mercado de $14.000.000:

1. Renta: declara el ingreso real
2. IVA: la base puede ajustarse a **$14.000.000** (art. 453)
3. IVA al 19%: **$2.660.000** en lugar de $1.900.000

**Ojo con el rastro.** Los pagos en efectivo dejan huella en los estados de cuenta del pagador y en sus registros contables. Un cruce los detecta.

**Recomendación:** declare el ingreso y, si puede, facture. La sanción por no facturar suele ser menor que el ajuste de base del art. 453 más la sanción por omisión.""",
"ET-335", 2026, art="ET arts. 335, 453 y 511",
computos=[10000000, 14000000, pct(14000000, 19), pct(10000000, 19)])
