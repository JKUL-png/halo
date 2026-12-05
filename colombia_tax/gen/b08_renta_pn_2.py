# -*- coding: utf-8 -*-
"""Lote 8: renta de personas naturales - deducciones, exenciones y obligaciones (26 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("Si mi salario promedio fue de 450 UVT, ¿qué parte de la cesantía queda exenta?",
"""El **80%**.

El numeral 4 del art. 206 del ET: el auxilio de cesantía y los intereses sobre cesantías están exentos cuando el ingreso mensual promedio de los seis últimos meses **no excede de 350 UVT**. Cuando lo supera, la parte no gravada se determina con la tabla del propio numeral:

| Salario mensual promedio | Parte no gravada |
|---|---|
| Entre 350 y 410 UVT | 90% |
| **Entre 410 y 470 UVT** | **80%** |
| Entre 470 y 530 UVT | 60% |
| Entre 530 y 590 UVT | 40% |
| Entre 590 y 650 UVT | 20% |
| De 650 UVT en adelante | 0% |

**Su caso: 450 UVT cae en el rango de 410 a 470 UVT → 80% no gravado.**

**Ejemplo en pesos de 2026.** Con la UVT de $52.374, 450 UVT equivalen a $23.568.300 mensuales de ingreso promedio. Si la cesantía acumulada es de $20.000.000:

1. Parte no gravada: 80% = **$16.000.000**
2. Parte gravada: 20% = **$4.000.000**

**Ojo:** el rango se mide con el **ingreso mensual promedio de los seis últimos meses**, no con el valor de la cesantía.""",
"ET-206", 2026, computos=[pct(20000000, 80), pct(20000000, 20), 450, 23568300])

add("¿Los intereses sobre cesantías tienen el mismo tratamiento que la cesantía?",
"""**Sí.** El numeral 4 del art. 206 del ET los trata juntos: declara exentos "el **auxilio de cesantía y los intereses sobre cesantías**", siempre que se cumpla la condición del ingreso mensual promedio.

**La condición:** que el ingreso mensual promedio en los **seis (6) últimos meses de vinculación laboral** **no exceda de 350 UVT**. Si lo excede, aplica la tabla de porcentajes del mismo numeral.

**Ejemplo.** Trabajador con ingreso mensual promedio de $15.000.000 en 2026:

1. 350 UVT × $52.374 = **$18.331.000** (aproximado por el art. 868)
2. $15.000.000 está por debajo del tope
3. Cesantía e intereses quedan **exentos en su totalidad**

**Ojo con el parágrafo 2 del art. 206:** la exención del **numeral 10** (el 25% de los pagos laborales) **no se otorga sobre las cesantías**. Es decir, la cesantía no puede beneficiarse dos veces: o va por el numeral 4, o no va.

**Y el art. 385** excluye la cesantía y sus intereses del procedimiento 1 de retención.""",
"ET-206", 2026, art="ET arts. 206 y 385", computos=[uvt(350, 2026), 15000000])

add("Recibí una indemnización por maternidad. ¿Paga renta?",
"""**No.** El numeral 2 del art. 206 del ET declara exentas las **indemnizaciones que impliquen protección a la maternidad**.

**Pero atención al parágrafo 1:** la exención de los numerales **1, 2, 3, 4 y 6** opera **únicamente sobre los valores que correspondan al mínimo legal** de que tratan las normas laborales. **El excedente no está exento** del impuesto de renta y complementarios.

**Qué implica.** Si la indemnización se paga por encima del mínimo legal, la diferencia sí es gravable.

**Ejemplo.** Indemnización de maternidad reconocida por encima del mínimo legal:

1. Parte equivalente al mínimo legal: **exenta**
2. Excedente: **gravable** en renta

**Compare con el numeral 1:** las indemnizaciones por **accidente de trabajo o enfermedad** tienen la misma exención y el mismo límite del parágrafo 1.

**Ojo:** no es una exención total e incondicional; el parágrafo 1 la acota al mínimo legal.""",
"ET-206", 2026)

add("¿Los gastos de entierro del trabajador están exentos?",
"""**Sí, hasta el mínimo legal.**

El numeral 3 del art. 206 del ET declara exento **lo recibido por gastos de entierro del trabajador**.

**Y el parágrafo 1 lo acota:** la exención de los numerales 1, 2, 3, 4 y 6 opera **únicamente sobre los valores que correspondan al mínimo legal** de las normas laborales; **el excedente no está exento**.

**Ejemplo.** Si el empleador reconoce una suma superior al mínimo legal por gastos de entierro:

1. Hasta el mínimo legal: **exento**
2. Exceso: **gravable**

**Por qué importa el detalle.** Muchas respuestas rápidas dicen "los gastos de entierro están exentos" y omiten el límite. El artículo sí lo pone.

**Contexto:** este numeral hace parte del mismo bloque de exenciones laborales que las indemnizaciones por accidente o enfermedad (numeral 1) y por maternidad (numeral 2), todas con el mismo tope del parágrafo 1.""",
"ET-206", 2026)

add("Soy militar y recibo seguro por muerte. ¿Paga renta?",
"""**No.** El numeral 6 del art. 206 del ET declara exentos:

- el **seguro por muerte**;
- las **compensaciones por muerte**;
- las **prestaciones sociales en actividad y en retiro** de los miembros de las **Fuerzas Militares** y de la **Policía Nacional**.

**Alcance subjetivo:** son beneficios de miembros de las Fuerzas Militares y de la Policía Nacional. No aplican a cualquier trabajador.

**Y el parágrafo 1:** la exención de ese numeral opera **únicamente sobre los valores que correspondan al mínimo legal** de las normas laborales; el excedente no está exento.

**Ejemplo.** Prestación social reconocida a un miembro de la Policía Nacional:

1. Hasta el mínimo legal: **exenta**
2. Excedente: **gravable**

**Compare con el numeral 8:** el **exceso del salario básico** percibido por Oficiales, Suboficiales y Soldados Profesionales de las Fuerzas Militares y por Oficiales, Suboficiales, Nivel Ejecutivo, Patrulleros y Agentes de la Policía Nacional también está exento. Son dos beneficios distintos del mismo artículo.""",
"ET-206", 2026)

add("¿El exceso de salario básico de un suboficial está exento?",
"""**Sí.** El numeral 8 del art. 206 del ET declara exento **el exceso del salario básico** percibido por:

- **Oficiales, Suboficiales y Soldados Profesionales** de las Fuerzas Militares;
- **Oficiales, Suboficiales, Nivel Ejecutivo, Patrulleros y Agentes** de la Policía Nacional.

**Qué significa "exceso del salario básico".** Es la diferencia entre lo efectivamente percibido y el salario básico, y esa diferencia queda exenta para esos grados y niveles.

**Ojo con el parágrafo 1.** Ese parágrafo acota las exenciones de los numerales **1, 2, 3, 4 y 6** al mínimo legal. El numeral **8 no está en esa lista**, así que no le aplica esa limitación. Es una diferencia relevante frente a las otras exenciones del artículo.

**Compare con el numeral 6:** seguro por muerte, compensaciones por muerte y prestaciones sociales en actividad y retiro de los mismos cuerpos. Y con el numeral 7: gastos de representación de magistrados, fiscales y jueces.""",
"ET-206", 2026)

add("Soy rector de una universidad pública. ¿Tengo gastos de representación exentos?",
"""**Sí, hasta el 50% de su salario.**

El numeral 9 del art. 206 del ET: están exentos los **gastos de representación de los rectores y profesores de universidades públicas**, los cuales **no podrán exceder del cincuenta por ciento (50%) de su salario**.

**Ejemplo.** Salario de $18.000.000 mensuales:

1. Tope: 50% de $18.000.000 = **$9.000.000**
2. Hasta ese valor, los gastos de representación quedan exentos

**El límite es del artículo, no una interpretación:** "no podrán exceder del cincuenta por ciento (50%)".

**Compare con el numeral 7:** para **Magistrados de Tribunales, sus Fiscales y Procuradores Judiciales**, el porcentaje exento es del **50%** de su salario; para los **Jueces de la República**, del **25%**. Son reglas análogas para cargos distintos.

**Ojo:** el beneficio es para **universidades públicas**; no cubre a rectores o profesores de universidades privadas.""",
"ET-206", 2026, art="ET arts. 206 y 336", computos=[pct(18000000, 50)])

_p16 = uvt(16, 2026)
add("¿Qué gastos por vivienda puedo restar de la base de retención?",
f"""El art. 387 del ET permite disminuir la base de retención por **intereses o corrección monetaria** de préstamos para **adquisición de vivienda**, en la forma que indique el reglamento.

**El texto dice:** en el caso de trabajadores con derecho a la deducción por intereses o corrección monetaria en virtud de préstamos para adquisición de vivienda, **la base de retención se disminuirá proporcionalmente en la forma que indique el reglamento**.

**Fíjese en lo que el artículo no trae:** no fija un tope en UVT ni un porcentaje para este concepto. Remite al reglamento y a una disminución **proporcional**.

**Otros conceptos del mismo artículo, con sus topes:**
- **pagos por salud**: hasta **16 UVT mensuales**;
- **dependientes**: hasta el **10% de los ingresos brutos** del mes, con máximo de **32 UVT mensuales**.

**Ejemplo del tope de salud en 2026:** 16 UVT × $52.374 = ${money(_p16.raw)}, aproximado a **${_p16.s}** por el art. 868.

**Y el parágrafo 2** define quiénes tienen la calidad de **dependientes**, con una lista de supuestos.""",
"ET-387", 2026, art="ET arts. 387 y 388", computos=[_p16])

add("¿Cuánto puedo deducir por pagos de salud en la retención mensual?",
f"""Hasta **16 UVT mensuales**.

El art. 387 del ET: el trabajador podrá disminuir de su base de retención los **pagos por salud**, siempre que el valor a disminuir mensualmente **no supere dieciséis (16) UVT mensuales**.

**En pesos de 2026**, con la UVT de $52.374:

1. 16 × $52.374 = ${money(_p16.raw)}
2. Art. 868: más de $10.000, al múltiplo de mil
3. Tope mensual: **${_p16.s}**

**Qué pagos califican** (literales del artículo):
a) pagos por **contratos de prestación de servicios a empresas de medicina prepagada** vigiladas por la Superintendencia Nacional de Salud, que impliquen protección al trabajador, su cónyuge, sus hijos y/o dependientes;
b) pagos por **seguros de salud** expedidos por compañías vigiladas por la Superintendencia Financiera, con la misma limitación.

**Ejemplo.** Pagos de medicina prepagada de $1.200.000 en el mes: solo puede disminuir **${_p16.s}**; el exceso no reduce la base.

**Ojo:** estos pagos deben cumplir las **condiciones de control** que señale el Gobierno Nacional.""",
"ET-387", 2026, computos=[_p16])

add("¿Cuánto puedo deducir por dependientes en la base de retención mensual?",
f"""Hasta el **10% de los ingresos brutos del mes**, con un **máximo de 32 UVT mensuales**.

El art. 387 del ET: el trabajador puede disminuir de su base de retención una deducción mensual **de hasta el 10% del total de los ingresos brutos** provenientes de la relación laboral o legal y reglamentaria del respectivo mes, **por concepto de dependientes**, **hasta un máximo de treinta y dos (32) UVT mensuales**.

**En pesos de 2026**, con la UVT de $52.374:

1. 32 × $52.374 = ${money(uvt(32, 2026).raw)}
2. Art. 868: al múltiplo de mil
3. Tope mensual: **${uvt(32, 2026).s}**

**Cómo operan los dos límites juntos.** Ejemplo con ingresos brutos de $50.000.000:

1. 10% de $50.000.000 = $5.000.000
2. Tope en UVT: **${uvt(32, 2026).s}**
3. Se toma el menor: **${uvt(32, 2026).s}**

**Ojo con la diferencia frente al art. 336.** En la **declaración de renta**, la deducción por dependientes es de **72 UVT por dependiente, hasta 4** (art. 336, numeral 3), adicional al límite del 40%/1.340 UVT. En la **retención mensual**, el tope es del 10% con máximo de 32 UVT. Son reglas distintas para momentos distintos.

**Y el parágrafo 2 del art. 387** define quiénes son dependientes.""",
"ET-387", 2026, art="ET arts. 336 y 387", computos=[uvt(32, 2026), pct(50000000, 10), 1340])

add("¿Quiénes cuentan como dependientes para la deducción?",
"""El **parágrafo 2 del art. 387** del ET los define. El texto consultado empieza así: "Para propósitos de este artículo tendrán la calidad de dependientes: **1. Los hijos del contribuyente** que...", y continúa con los demás supuestos y sus condiciones.

**Qué significa.** La calidad de dependiente **no se presume** por convivencia o por parentesco informal: hay que encajar en uno de los supuestos del parágrafo, con las condiciones que cada uno exige (edad, dependencia económica, estudios, discapacidad, entre otras).

**Por qué importa.** De esa calificación depende:
- la deducción mensual del art. 387 (10% de los ingresos, máximo 32 UVT);
- la deducción de **72 UVT por dependiente hasta 4** del art. 336, numeral 3, en la declaración.

**Advertencia honesta:** el texto del parágrafo 2 que llegó en la fuente está **incompleto** (se corta en el numeral 1). Por eso aquí no se enumeran todos los supuestos: no están completos en el material disponible.

**Recomendación.** Antes de aplicar la deducción, revise la versión íntegra del parágrafo 2.""",
"ET-387", 2026, art="ET arts. 336 y 387")

add("¿La limitación del 40% aplica a las pensiones?",
"""**No.** El art. 388 del ET exceptúa expresamente las pensiones de ese límite.

El artículo permite detraer de la base de retención:
1. los **ingresos no constitutivos de renta ni ganancia ocasional** que la ley prevé de manera taxativa;
2. las **deducciones del art. 387** y las **rentas exentas** que la ley prevé de manera taxativa.

**Y fija el límite:** la suma total de deducciones y rentas exentas **no podrá superar el 40%** del resultado de restar del pago los ingresos no constitutivos de renta imputables.

**La excepción textual:** "esta limitación **no aplicará** en el caso del pago de **pensiones** de jubilación, invalidez, vejez, de sobrevivientes y sobre riesgos profesionales, las **indemnizaciones sustitutivas** de las pensiones y las **devoluciones de ahorro pensional**".

**Ejemplo.** Pensión de $40.000.000 con deducciones y rentas exentas de $20.000.000:

1. Por ser pensión, no aplica el tope del 40%
2. Se pueden restar los $20.000.000 completos, si califican

**Ojo:** la excepción es solo para el límite del 40%, no para la procedencia de cada deducción.""",
"ET-388", 2026, computos=[40000000, 20000000])

add("¿Qué pasa si mis gastos superan el tope indicativo del 60%?",
"""Debe **informarlo expresamente** en la declaración de renta, de manera informativa.

El art. 336-1 del ET: para las rentas de trabajo en las cuales procedan costos y gastos deducibles, estos se estiman en el **60% de los ingresos brutos**. Cuando el contribuyente **exceda el tope indicativo**, deberá **indicarlo expresamente en su declaración**, de manera informativa, y la DIAN incluirá la casilla correspondiente en el formulario.

**Sanción por no informar:** el incumplimiento de esa obligación informativa está sometido a la sanción del **literal d) del numeral 1 del art. 651** del ET.

**Ejemplo.** Rentas de trabajo sin relación laboral por $100.000.000:

1. Tope indicativo: 60% = **$60.000.000**
2. Gastos declarados: $75.000.000
3. Exceso: $15.000.000
4. Debe marcarse la casilla informativa

**Dos precisiones:**
- es un tope **indicativo**, no un límite absoluto: se puede exceder, pero informando;
- los gastos deben estar soportados con **factura electrónica de venta**, **comprobante de nómina electrónica** o **documentos equivalentes electrónicos**.""",
"ET-336-1", 2026, art="ET arts. 336-1 y 651", computos=[pct(100000000, 60), 75000000, 15000000])

add("Soy extranjero sin residencia y todos mis ingresos fueron retenidos. ¿Debo declarar?",
"""**No**, si se cumple la condición del numeral 2 del art. 592 del ET.

Ese numeral exceptúa de declarar a las **personas naturales o jurídicas extranjeras sin residencia o domicilio** en el país, cuando:

1. **la totalidad de sus ingresos** hubiere estado sometida a la retención en la fuente de los **arts. 407 a 411**;
2. y esa retención, **así como la retención por remesas cuando fuere del caso**, les hubiere sido practicada.

**Las dos condiciones son acumulativas.** No basta con que le hayan retenido: hay que estar cubierto por esos artículos y que la retención se haya practicado efectivamente.

**Ejemplo.** Persona natural extranjera sin residencia, cuyos únicos ingresos en Colombia fueron pagos sometidos a la retención de esos artículos y efectivamente retenidos: no está obligada a declarar.

**Ojo:** si tuvo ingresos **no** cubiertos por esos artículos, la excepción no aplica y debe revisar los demás supuestos.

**Conexión:** el art. 406 obliga a retener sobre rentas de fuente nacional pagadas a extranjeros sin domicilio.""",
"ET-592", 2026, art="ET arts. 406, 407 y 592")

add("Estoy en el monotributo. ¿Debo presentar declaración de renta?",
"""**No**, según el numeral 5 del art. 592 del ET, que exceptúa de declarar a **las personas naturales que pertenezcan al monotributo**.

**Qué implica.** El monotributo es un régimen simplificado con su propia mecánica de pago; sus integrantes no presentan la declaración ordinaria de renta mientras pertenezcan a él.

**Cuidado con la lectura amplia.** La excepción es para quienes **pertenecen** al régimen, no para quien simplemente tuvo ingresos pequeños. Si no está formalmente en el monotributo, aplican los topes del numeral 1.

**Ejemplo.** Persona natural inscrita en el monotributo: no presenta declaración de renta por esa condición.

**Ojo:** si sus ingresos o su patrimonio crecen hasta el punto de quedar excluido del régimen, vuelve la obligación por las reglas generales.

**Advertencia:** el monotributo ha sido objeto de reformas normativas; confirme su vigencia y condiciones en la versión actual del Estatuto.""",
"ET-592", 2026)

add("¿Qué significa que el 80% de mis ingresos deba ser laboral?",
"""Es una de las condiciones del art. 593 del ET para que un asalariado no esté obligado a declarar.

El artículo exige que los ingresos brutos **provengan por lo menos en un 80% de pagos originados en una relación laboral o legal y reglamentaria**.

**Cómo se calcula.** Se toma el total de ingresos brutos del año y se verifica qué proporción vino de la relación laboral. Debe ser **igual o superior al 80%**.

**Ejemplo.** Ingresos brutos de $100.000.000, de los cuales $85.000.000 son salario:

1. Proporción laboral: 85% 
2. Cumple el requisito del 80%
3. Si además no supera 4.500 UVT de patrimonio y no es responsable de IVA, no declara

**Lo que no entra en el cálculo** (parágrafo 2): los ingresos por **enajenación de activos fijos**, ni los provenientes de **loterías, rifas, apuestas o similares**.

**Y el parágrafo 3:** dentro de los ingresos de la relación laboral **se entienden incorporadas las pensiones** de jubilación, vejez, invalidez y muerte.""",
"ET-593", 2026, computos=[85000000, 100000000, 1400])

add("Si vendo un activo fijo, ¿eso me obliga a declarar renta?",
"""**No por sí solo, pero cuidado con el efecto en los cálculos.**

El **parágrafo 2 del art. 593** del ET: dentro de los ingresos que sirven de base para el cómputo del inciso 1 y del numeral 3 de ese artículo, **no deben incluirse** los correspondientes a la **enajenación de activos fijos**, ni los provenientes de **loterías, rifas, apuestas o similares**.

**Qué significa.** Para medir el 80% de ingresos laborales y para los topes de asalariado, esos ingresos se excluyen.

**Pero ojo:** el art. 592, numeral 1, mide los **ingresos brutos** del año contra 1.400 UVT, y allí la venta de un activo fijo sí puede incidir en el total. Son dos pruebas distintas:
- **art. 593** (asalariados): excluye activos fijos del cómputo;
- **art. 592, numeral 1**: habla de ingresos brutos sin esa exclusión expresa.

**Ejemplo.** Asalariado que vende un apartamento por $200.000.000: esa venta no cuenta para el 80% del art. 593, pero conviene revisar el efecto en los topes generales y en la obligación de declarar.

**Recomendación.** Analice las dos pruebas por separado, no una sola.""",
"ET-593", 2026, art="ET arts. 592 y 593", computos=[200000000, 1400])

add("¿Qué es la reexpresión de valores en UVT del art. 868-1?",
"""Es una **tabla de conversión** que traduce cifras que estaban en salarios mínimos o en pesos a **UVT**.

El art. 868-1 del ET: los valores absolutos contenidos en las normas relativas a los impuestos sobre la renta y complementarios, **IVA**, timbre nacional, patrimonio, gravamen a los movimientos financieros, procedimiento y sanciones, **convertidos a UVT, son los siguientes**...

Y la tabla trae columnas como: número, norma, valor en salarios mínimos (SMLV), valor en pesos y **número de UVT**.

**Ejemplos que aparecen en el texto consultado:**
- **art. 108-1, parágrafo**, E.T.: 30 salarios mínimos, $12.240.000, **610 UVT**;
- **art. 206, numeral 5**, E.T.: dos valores iguales, 50 salarios mínimos, $20.400.000, **1.000 UVT**;
- **art. 420, literal d)**, E.T.: primer valor 1 salario mínimo, $408.000, **20 UVT**; segundo valor 14 salarios mínimos, $5.712.000, **290 UVT**.

**Para qué sirve.** Permite leer normas antiguas expresadas en pesos o en salarios mínimos y aplicarlas en UVT, que es la unidad vigente.

**Ojo:** la tabla es extensa y el texto consultado la trae parcialmente.""",
"ET-868-1", 2026, art="ET arts. 420, 868 y 868-1")

add("¿Cómo se lee la tabla del art. 868-1 si mi norma está en salarios mínimos?",
"""Se busca la fila de la norma y se toma la columna de **UVT**.

El art. 868-1 del ET tiene una estructura de columnas: **número**, **norma**, **valor en SMLV**, **valor en pesos** y **número de UVT**. La última columna es la que se usa hoy, porque el art. 868 dispone que **todas las cifras y valores absolutos de las normas tributarias se expresan en UVT**.

**Ejemplo con una fila del texto consultado.** Art. 640-1, E.T., primer valor:

1. Valor en salarios mínimos: **200 SMLV**
2. Valor en pesos: **$81.600.000**
3. Número de UVT: **4.100**

**Cómo se verifica la coherencia.** Si el salario mínimo de la época era $408.000, entonces 200 × $408.000 = $81.600.000, y al dividir por el valor de la UVT de esa época se obtienen las 4.100 UVT.

**Por qué importa.** Una norma antigua que decía "200 salarios mínimos" hoy se aplica como **4.100 UVT**, y al convertir a pesos se usa la UVT del año correspondiente ($52.374 en 2026), no el salario mínimo actual.

**Ojo:** el texto consultado trae la tabla **parcialmente**; para una fila específica hay que ir a la versión completa.""",
"ET-868-1", 2026, art="ET arts. 640-1, 868 y 868-1")

add("Recibo dividendos de una sociedad extranjera. ¿Cómo tributan?",
"""Se someten al régimen de la cédula de dividendos, con la regla específica del art. 242.

El art. 342 del ET incluye en esa cédula los dividendos recibidos de **sociedades y entidades nacionales** y de **sociedades y entidades extranjeras**, y los declara **renta gravable** en cabeza de los socios personas naturales residentes.

**La regla del art. 242:** "A esta misma tarifa estarán gravados los dividendos y participaciones **recibidos de sociedades y entidades extranjeras**". Y esa "misma tarifa" es la del **art. 240**, aplicada en el caso de utilidades gravadas.

**Es decir:** los dividendos del exterior se alinean con el tratamiento de los provenientes de **utilidades gravadas**, no con el de las no constitutivas de renta.

**Ejemplo.** Dividendo de una sociedad extranjera por $30.000.000: entra a la cédula de dividendos y tributa a la tarifa del art. 240, no a la del art. 241.

**Ojo:** la cédula de dividendos **no admite costos ni deducciones** (art. 330), y puede haber retención en la fuente si aplica el art. 389.""",
"ET-342", 2026, art="ET arts. 240, 242, 330 y 342", computos=[30000000])

add("Tengo dividendos de dos subcédulas. ¿Cómo los declaro?",
"""En **dos subcédulas separadas**, cada una con su tarifa.

El art. 343 del ET: para determinar la renta líquida cedular se conforman dos subcédulas:

1. **Primera:** dividendos y participaciones distribuidos según el cálculo del **numeral 3 del art. 49** del ET. Su renta líquida está gravada a la tarifa del **inciso 1 del art. 242**.
2. **Segunda:** dividendos y participaciones provenientes de utilidades calculadas de conformidad con el **parágrafo 2 del art. 49**. El artículo remite al tratamiento que allí se indica.

**Cómo se ve en la práctica.** Si recibió $40.000.000 de dividendos no constitutivos (primera subcédula) y $25.000.000 de utilidades gravadas (segunda):

1. Subcédula 1: $40.000.000, a la tarifa del inciso 1 del art. 242 (que remite al art. 241)
2. Subcédula 2: $25.000.000, con el tratamiento del parágrafo 2 del art. 49
3. **No se suman en una sola base**

**Y el art. 242** precisa que en la segunda el impuesto del inciso anterior **se aplica una vez disminuido** el impuesto correspondiente.

**Ojo:** no hay costos ni deducciones en ninguna de las dos (art. 330).""",
"ET-343", 2026, art="ET arts. 49, 242 y 343", computos=[40000000, 25000000])

add("¿Por qué el art. 206 tiene un parágrafo que limita sus exenciones?",
"""Porque el **parágrafo 1** evita que las exenciones laborales cubran pagos por encima del mínimo legal.

El texto: la exención prevista en los numerales **1, 2, 3, 4 y 6** de ese artículo **opera únicamente sobre los valores que correspondan al mínimo legal** de que tratan las normas laborales; **el excedente no está exento** del impuesto de renta y complementarios.

**Qué numerales cubre el límite:** indemnizaciones por accidente o enfermedad (1), indemnizaciones de maternidad (2), gastos de entierro (3), cesantía e intereses (4) y seguro por muerte y prestaciones de las Fuerzas Militares y Policía (6).

**Qué numerales quedan fuera:** el **7** (gastos de representación de magistrados y jueces), el **8** (exceso de salario básico de militares y policías), el **9** (gastos de representación de rectores y profesores de universidades públicas) y el **10** (25% de pagos laborales).

**Ejemplo.** Indemnización por accidente de trabajo que excede el mínimo legal:

1. Hasta el mínimo legal: **exenta**
2. Excedente: **gravable**

**Y el parágrafo 2** agrega otro límite: la exención del **numeral 10** no se otorga sobre las **cesantías**, ni sobre la porción de ingresos excluida por otras disposiciones, ni sobre la parte gravable de las pensiones.""",
"ET-206", 2026)

add("¿Puedo aplicar el 25% de renta exenta sobre las cesantías?",
"""**No.** El **parágrafo 2 del art. 206** del ET lo prohíbe expresamente.

El texto: la exención prevista en el **numeral 10** (el 25% de los pagos laborales, limitado a 790 UVT anuales) **no se otorgará sobre las cesantías**, **sobre la porción de los ingresos excluida o exonerada** del impuesto de renta por otras disposiciones, **ni sobre la parte gravable de las pensiones**.

**Qué evita.** El doble beneficio: la cesantía ya tiene su propia exención en el numeral 4 (con la tabla de 350 UVT), y no puede además recibir el 25%.

**Ejemplo.** Trabajador con cesantía de $20.000.000 y salario de $80.000.000:

1. El 25% se calcula sobre los **pagos laborales**, excluida la cesantía
2. Base para el 25%: $80.000.000 (sin la cesantía)
3. 25% = $20.000.000, sujeto al tope de 790 UVT

**Y el parágrafo agrega:** "La exención del factor prestacional a que se refiere el artículo 18 de la Ley 50 de 1990 queda sustituida por lo previsto en este numeral".

**Consecuencia.** El orden de aplicación importa: primero se identifica qué está excluido, y solo después se aplica el 25%.""",
"ET-206", 2026, art="ET arts. 206 y 336", computos=[20000000, 80000000])

add("¿Qué requisitos hay para la exención de pensiones del numeral 5?",
"""El **parágrafo 3 del art. 206** del ET lo exige: para tener derecho a la exención del **numeral 5**, el contribuyente debe **cumplir los requisitos necesarios para acceder a la pensión**, de acuerdo con la **Ley 100 de 1993**.

**Qué implica.** No basta con recibir un pago llamado "pensión": hay que tener el derecho pensional conforme a la Ley 100.

**Y el numeral 5** fija el alcance del beneficio: las pensiones de jubilación, invalidez, vejez, de sobrevivientes y sobre riesgos profesionales **están gravadas solo en la parte del pago mensual que exceda de 1.000 UVT** (a partir del 1 de enero de 1998).

**Ejemplo.** Pensión de $70.000.000 mensuales en 2026:

1. Umbral: 1.000 UVT × $52.374 = **$52.374.000**
2. Exceso: $70.000.000 − $52.374.000 = **$17.626.000**
3. Esa es la parte gravada por el numeral 5

**Ojo:** si no se cumplen los requisitos de la Ley 100, la exención no procede aunque el pago se denomine pensión.

**Conexión:** el art. 337 regula la cédula de pensiones y remite a este numeral para la renta líquida cedular.""",
"ET-206", 2026, art="ET arts. 206 y 337", computos=[uvt(1000, 2026), 17626000])

add("¿Cuánto cambian los topes de renta entre 2024 y 2026?",
"""Cambian **cada año** porque están en UVT y la UVT se reajusta con el IPC.

**El tope de ingresos para no declarar (art. 592, numeral 1): 1.400 UVT**

| Año | UVT | 1.400 UVT |
|---|---|---|
| 2024 | $47.065 | $65.891.000 |
| 2025 | $49.799 | $69.719.000 |
| 2026 | $52.374 | $73.324.000 |

**El tope de patrimonio (4.500 UVT)**

| Año | UVT | 4.500 UVT |
|---|---|---|
| 2024 | $47.065 | $211.793.000 |
| 2025 | $49.799 | $224.096.000 |
| 2026 | $52.374 | $235.683.000 |

**Ejemplo práctico.** Una persona con ingresos de $70.000.000 y patrimonio de $215.000.000:

- en **2024** habría superado el tope de patrimonio ($211.793.000) y estaría obligada a declarar;
- en **2026** cumple ambos topes y no estaría obligada.

**Conclusión.** Las cifras en UVT no cambian; lo que cambia es su equivalente en pesos. Por eso una respuesta que diga solo "1.400 UVT" es correcta, y una que diga solo un monto en pesos sin año es incompleta.""",
"ET-592", 2026, computos=[uvt(1400, 2024), uvt(1400, 2025), uvt(1400, 2026),
                          uvt(4500, 2024), uvt(4500, 2025), uvt(4500, 2026)])
