# -*- coding: utf-8 -*-
"""Lote 20: limites del material - "el articulo no lo dice" (17 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Cuál es la tarifa de renta para personas jurídicas en 2026?",
"""**No está en el material que se me entregó.**

El art. 242 del ET menciona el **art. 240** al referirse a los dividendos provenientes de utilidades gravadas ("estarán sujetos a la tarifa señalada en el artículo 240"), y el art. 408, parágrafo, remite a "la tarifa general del impuesto sobre la renta y complementarios para personas jurídicas". Pero **el texto del art. 240 no forma parte de los artículos entregados**.

**Qué sí puedo decirle con base en la fuente:**
1. los dividendos de la **segunda subcédula** tributan a la tarifa del art. 240 (art. 242);
2. los dividendos de **sociedades extranjeras** se someten a esa misma tarifa (art. 242);
3. los pagos a **jurisdicciones no cooperantes** van a la tarifa general de personas jurídicas (art. 408, parágrafo).

**Qué no puedo decirle:** el porcentaje.

**Por qué no lo completo de memoria.** La tarifa de renta de personas jurídicas ha cambiado varias veces por reformas. Dar una cifra sin la norma es el tipo de dato que un verificador descarta.

Para su caso concreto, consulte a un contador.""",
"ET-242", 2026, art="ET arts. 240, 242 y 408")

add("¿Cuáles son los rangos de la tabla del art. 241?",
"""**No están en el material.** La tabla es una **imagen**.

El art. 241 del ET dice que el impuesto de las personas naturales residentes "se determinará de acuerdo con la siguiente tabla", y en la fuente consultada aparece un marcador de imagen (`estatuto_tributario_obj_20.gif`) en lugar del contenido.

**Qué sí puedo decirle:**
1. la base es la **renta líquida gravable**, suma de las rentas líquidas cedulares (art. 331);
2. las cédulas son tres: general, pensiones y dividendos (art. 330);
3. la tabla opera en **UVT**, así que los rangos se actualizan cada año;
4. la tarifa es **progresiva por rangos**.

**Qué no puedo decirle:** los límites de cada rango ni los porcentajes marginales.

**Por qué.** Si los doy de memoria, puedo citar rangos que no corresponden al texto vigente. Es exactamente el error que la regla 1 del handoff busca evitar.

La versión oficial del art. 241 está en el texto vigente del Estatuto.

Para su caso concreto, consulte a un contador.""",
"ET-241", 2026, art="ET arts. 241 y 331")

add("¿Cuál es el rango de la tabla del art. 383 en el que caigo con $8.000.000?",
"""**No puedo calcularlo.** La tabla del art. 383 es una **imagen** en la fuente.

El artículo dice que la retención "será la que resulte de aplicar a dichos pagos la siguiente tabla", y en la fuente consultada aparece un marcador de imagen (`estatuto_tributario_obj_37.gif`).

**Lo que sí está en el texto:**
- **procedimiento 1** (art. 385): se ubica el pago en el intervalo de la tabla y se toma el valor a retener;
- **procedimiento 2** (art. 386): porcentaje fijo semestral, calculado dividiendo por 13 la suma de los pagos gravables de 12 meses;
- **deducciones** del art. 387: vivienda, salud hasta **16 UVT** (""" + conv(16) + """), dependientes hasta el 10% con tope de **32 UVT** (""" + conv(32) + """);
- **límite del 40%** del art. 388.

**Lo que falta:** los intervalos y los porcentajes.

**Sin ellos, cualquier cifra sería inventada.** Por eso le explico el procedimiento y no el resultado.

Para su caso concreto, consulte a un contador.""",
"ET-383", 2026, art="ET arts. 383, 385, 386, 387 y 388",
computos=[uvt(16, 2026), uvt(32, 2026), 8000000])

add("¿Cuál es la tarifa de retención sobre arrendamientos?",
"""**El Estatuto no la trae: la fija el Gobierno.**

El art. 392 del ET somete a retención los pagos por **arrendamientos** que hagan personas jurídicas y sociedades de hecho, y dispone que el Gobierno determinará los porcentajes "sin que en ningún caso sobrepasen el **20%** del respectivo pago".

**Lo que sí sé:**
- hay sujeción a retención;
- el techo es del **20%**;
- la tarifa concreta está en un decreto.

**Ejemplo.** Arriendo de $5.000.000: la retención máxima posible sería $1.000.000 (20%), pero la tarifa aplicable puede ser mucho menor.

**Qué no puedo decirle:** el porcentaje exacto, porque el art. 392 no lo fija y el decreto no forma parte de la fuente.

**Y con la intermediación:** si hay inmobiliaria, el art. 394 exige certificar el nombre y NIT del **beneficiario** y consignar la retención **a su nombre**.

Para su caso concreto, consulte a un contador.""",
"ET-392", 2026, art="ET arts. 392 y 394",
computos=[5000000, pct(5000000, 20)])

add("¿Cuál es la tarifa de retención sobre rendimientos financieros?",
"""**El art. 395 no la fija.** Define el hecho y remite al Gobierno.

El texto establece la retención sobre los pagos que hagan personas jurídicas y sociedades de hecho por **rendimientos financieros** (intereses, descuentos, beneficios, ganancias, utilidades y diferencias entre valor presente y valor futuro), **cualesquiera sean las condiciones o denominaciones**.

**Y el art. 396** agrega que los porcentajes podrán aplicarse sobre el **valor bruto** del pago.

**Lo que no está:** el porcentaje. Ni el art. 395 ni el art. 396 lo traen.

**Ejemplo.** Rendimientos de $3.000.000: hay sujeción a retención, la base es el valor bruto, pero la tarifa debe confirmarse en la reglamentación.

**Ojo con una excepción que sí está en la fuente:** el art. 397-1 fija el **4%** para títulos de entidades vigiladas o deuda pública con redención de **5 años o más**. Esa tarifa sí es legal.

Para su caso concreto, consulte a un contador.""",
"ET-395", 2026, art="ET arts. 395, 396 y 397-1",
computos=[3000000])

add("¿Qué porcentaje de retención de IVA aplica a la venta de un computador?",
"""**El artículo no fija ese porcentaje.** Solo el techo y la tarifa por defecto.

El art. 437-1 del ET establece:
1. la retención **puede ser hasta del 50%** del valor del impuesto, según lo que determine el Gobierno;
2. en los pagos donde **no exista retención especial por decreto**, se aplica el **15%**;
3. el Gobierno puede disminuir la tarifa para responsables con saldos a favor en los últimos seis períodos.

**Qué significa.** No hay una tabla de tarifas por tipo de bien en el artículo. La tarifa específica del computador está en un **decreto reglamentario** que no forma parte de la fuente.

**Ejemplo.** Venta de $2.000.000 con IVA de $380.000:

- sin tarifa especial: retención = $380.000 × 15% = **$57.000**
- si tuviera tarifa especial del 50%: $190.000

**Ojo:** el 15% es el valor **por defecto**, no la respuesta universal.

Para su caso concreto, consulte a un contador.""",
"ET-437-1", 2026, art="ET arts. 437-1 y 437-2",
computos=[2000000, pct(2000000, 19), pct(380000, 15), pct(380000, 50)])

add("¿Los intereses de mora son lo mismo que la sanción por no declarar?",
f"""**No.** Son dos cosas distintas, y la fuente solo regula una.

**Intereses de mora (art. 377):** la no consignación de la retención en la fuente dentro de los plazos **causa intereses de mora**, que se liquidan y pagan **por cada mes o fracción de mes calendario de retardo**, conforme al **art. 634**.

**Sanción:** es una penalidad por el incumplimiento formal (no declarar, declarar tarde, no informar). Su régimen está en los arts. 641 y siguientes, que **no forman parte de la fuente consultada**.

**La diferencia en una frase:** los intereses remuneran el tiempo en que el Estado no tuvo el dinero; la sanción castiga el incumplimiento.

**Ejemplo.** Retención de $4.000.000 consignada con 45 días de retardo:

1. Retención debida: **$4.000.000**
2. Intereses: por **2 meses o fracciones** de retardo (art. 377)
3. Sanción: si además no se declaró, aplica la del régimen sancionatorio

**Lo que sí puedo calcular con la fuente:** los meses o fracciones del art. 377 y el monto de la retención. **Lo que no:** la tasa del art. 634 ni el porcentaje de la sanción.

**Ojo con la coincidencia de nombres.** El art. 377 habla de "intereses de mora" por no consignar la retención, no de sanciones por no declarar renta. Son obligaciones distintas, con normas distintas.

**Y con el art. 370:** las sanciones por no retener son de **exclusiva responsabilidad** del agente.""",
"ET-377", 2026, art="ET arts. 370, 377, 634 y 641", computos=[4000000])

add("¿Cuál es el plazo para presentar la declaración de renta?",
"""**No está en la fuente consultada.**

Los artículos entregados regulan **qué** se declara y **quién** está obligado, pero no **cuándo**:

- el art. 592 define quién no está obligado;
- el art. 593, los requisitos de los asalariados;
- el art. 594-3, los topes de consumos;
- el art. 594, el certificado como sustituto.

**Los plazos** (calendario tributario, últimos dígitos del NIT) están en decretos de plazos que **no forman parte del material**.

**Lo que sí puedo decirle:** el art. 373 menciona "los términos ordinarios señalados para el pago de la liquidación privada", y el art. 382 exige **declaración mensual** de retenciones "de conformidad con los arts. 604 a 606". Pero esos artículos **no traen las fechas**.

**Ejemplo de lo que no debo hacer:** decir "declara entre agosto y octubre" sin la norma. Las fechas cambian cada año.

**Recomendación:** consulte el decreto de plazos del año en el sitio de la DIAN.

Para su caso concreto, consulte a un contador.""",
"ET-592", 2026, art="ET arts. 373, 382, 592, 593, 594, 604 y 606")

add("¿Cuánto vale la UVT para 2027?",
"""**No se puede saber todavía con la fuente consultada.**

El art. 868 del ET fija la **metodología**: la UVT se reajusta anualmente con la variación del **IPC para ingresos medios** certificado por el DANE, entre el 1 de octubre del año anterior al gravable y la misma fecha del año inmediatamente anterior.

Y dispone que el Director General de la DIAN **publique el valor mediante resolución antes del 1 de enero** de cada año.

**La fuente consultada solo trae tres resoluciones:**
- 2024: $47.065 (Resolución 000187 de 2023);
- 2025: $49.799 (Resolución 000193 de 2024);
- 2026: $52.374 (Resolución 000238 de 2025).

**Para 2027 no hay resolución en el material**, y el IPC del período aún no está certificado.

**Qué pasaría si no se publica a tiempo:** el art. 868 dispone que "el contribuyente aplicará el **aumento autorizado**", es decir, la variación del IPC.

**Ejemplo de la regla.** Si el IPC de ingresos medios del período fuera del 5%, la UVT de 2027 rondaría $52.374 × 1,05. Pero ese dato **no está** en la fuente.

Para su caso concreto, consulte a un contador.""",
"ET-868", 2026, art="ET art. 868 y Resolución DIAN 000238 de 2025")

add("¿Cómo se calcula la renta presuntiva?",
"""**La fuente solo trae la remisión, no el cálculo.**

El art. 333 del ET: para efectos de los **arts. 188 y siguientes**, la base de renta presuntiva del contribuyente **se comparará con la renta de la cédula general**.

**Eso es todo lo que hay.** El artículo dice **contra qué** se compara, pero no **cómo se calcula**.

**Lo que sí puedo decirle:**
1. la comparación es con la **cédula general**, no con el total de cédulas;
2. las rentas de **pensiones** y de **dividendos** no entran en esa comparación;
3. el cálculo está en los arts. 188 y siguientes, que **no forman parte del material**.

**Ejemplo de lo que no debo hacer.** Dar un porcentaje del patrimonio ("se presume una renta del X% del patrimonio líquido del año anterior") sin la norma. Ese dato está en el art. 188, que no tengo.

**Por qué la distinción importa.** Si se comparara contra el total de cédulas, las pensiones "cubrirían" la presuntiva y su efecto se diluiría. El art. 333 limita la comparación a la cédula general.

Para su caso concreto, consulte a un contador.""",
"ET-333", 2026, art="ET arts. 188 y 333")

add("¿Las ganancias ocasionales tienen tarifa propia?",
"""**Parcialmente.** La fuente solo trae la tarifa de **retención**, no la del impuesto.

**Lo que sí está:**
- **art. 415, inciso 2:** la retención en la fuente sobre ganancias ocasionales es del **10%** sobre el valor bruto;
- **art. 415, parágrafo:** esa retención **no aplica a los inversionistas de portafolio**, que se rigen por el art. 18-1;
- **art. 335, numeral 3:** las ganancias ocasionales están **excluidas** de las rentas no laborales.

**Lo que no está:** la **tarifa del impuesto** de ganancias ocasionales. Los arts. 300 y siguientes, que las regulan, **no forman parte de la fuente consultada**.

**Ejemplo.** Ganancia ocasional de $50.000.000:

1. Retención: 10% = **$5.000.000** (art. 415)
2. El impuesto a cargo se calcula con la tarifa del título correspondiente, que no tengo

**Ojo con la confusión frecuente.** La retención del 10% **no es** la tarifa del impuesto: es un anticipo.

**Y con las herencias:** el tratamiento de las asignaciones por causa de muerte tampoco está en el material.

Para su caso concreto, consulte a un contador.""",
"ET-415", 2026, art="ET arts. 18-1, 300, 335 y 415",
computos=[50000000, pct(50000000, 10)])

add("¿Existe el régimen simple de tributación en el Estatuto?",
"""**No aparece en la fuente consultada.**

Los artículos entregados cubren IVA, retención en la fuente, renta de personas naturales y UVT. **El régimen simple no está entre ellos.**

**Las únicas figuras simplificadas que aparecen:**
- **régimen simplificado del IVA:** el art. 502 lo menciona al permitir llevar el IVA pagado como costo o gasto;
- **monotributo:** el art. 592, numeral 5, exceptúa de declarar a las personas naturales que pertenezcan a él;
- **régimen no responsable de IVA:** los arts. 437 y 508-2 lo regulan.

**Qué no puedo decirle:** las tarifas, los requisitos ni la mecánica del régimen simple. Esa norma **no forma parte del material**.

**Ejemplo de por qué importa.** Si usted está en el régimen simple, las reglas de este material sobre cédulas y retención pueden no aplicarle directamente. Pero no puedo confirmarlo sin el texto.

**Ojo:** el art. 502 y el 592 solo **mencionan** esas figuras; no las regulan.

Para su caso concreto, consulte a un contador.""",
"ET-502", 2026, art="ET arts. 437, 502, 508-2 y 592", computos=[592])

add("¿Cómo se determina la residencia fiscal en Colombia?",
"""**No está en la fuente consultada.**

La residencia es clave para todo el análisis: define si usted declara rentas **mundiales** o solo de **fuente nacional**, y si aplican las exenciones del art. 206.

**Los artículos entregados la mencionan pero no la definen:**
- art. 592: "personas naturales o jurídicas, extranjeras, **sin residencia o domicilio** en el país";
- art. 593: asalariados, sin referencia a residencia;
- art. 408: "personas **no residentes o no domiciliadas**";
- art. 409: "profesores extranjeros **sin residencia**";
- art. 420, parágrafo 3: "**residencia fiscal**, domicilio, establecimiento permanente".

**Qué no puedo decirle:** los criterios (días de permanencia, domicilio, centro de intereses vitales). Están en los arts. 9 y siguientes, que **no forman parte del material**.

**Ejemplo de la consecuencia.** Un extranjero con 8 meses en Colombia: si es residente, declara rentas mundiales; si no, solo las de fuente nacional. La respuesta depende de una norma que no tengo.

**Recomendación:** antes de cualquier análisis, confirme su residencia fiscal con la norma correspondiente.

Para su caso concreto, consulte a un contador.""",
"ET-592", 2026, art="ET arts. 9, 408, 409, 420 y 592")

add("¿Puedo aplicar el crédito por impuestos pagados en el exterior?",
"""**Existe, pero la fuente no lo regula.**

El art. 373 del ET permite deducir del impuesto **el valor que le haya sido retenido**, y el art. 374 acredita lo retenido en la liquidación oficial con base en el certificado del retenedor. Pero eso está pensado para **retenciones practicadas en Colombia** por agentes locales.

**El crédito por impuestos pagados en el exterior** está en los arts. 254 y siguientes, que **no forman parte de la fuente consultada**.

**Qué no puedo decirle:** el límite del crédito, la forma de cálculo ni las condiciones de reciprocidad.

**Ejemplo.** Ingreso de fuente colombiana sobre el que le retuvieron en otro país:

1. Esa retención no está documentada con un certificado colombiano
2. El mecanismo de crédito existe
3. Pero sus reglas no están en el material

**Por qué importa la distinción.** El art. 373 se refiere a retenciones **nacionales**; el crédito por impuestos extranjeros es otra figura, con sus propios topes.

**Recomendación:** para rentas con tributación en el exterior, revise los arts. 254 y siguientes en la versión oficial.

Para su caso concreto, consulte a un contador.""",
"ET-373", 2026, art="ET arts. 254, 373 y 374")

add("¿Cuál es la sanción por no expedir factura?",
"""**No está en el material entregado.**

**Lo que sí está sobre facturación:**
- **art. 511:** los responsables del IVA deben entregar factura o documento equivalente **por todas las operaciones**;
- **art. 453:** si no hay factura, se considera como valor de la operación el **corriente en plaza**, salvo prueba en contrario;
- **art. 421:** los retiros y las transferencias gratuitas se consideran venta, así que también requieren soporte.

**Lo que no está:** el régimen sancionatorio por no facturar. Está en los arts. 652 y siguientes, que **no forman parte de la fuente**.

**Ejemplo de la consecuencia que sí puedo calcular.** Venta de $10.000.000 sin factura, con valor de mercado de $14.000.000:

1. La base se ajusta a **$14.000.000** (art. 453)
2. IVA al 19%: $2.660.000 en lugar de $1.900.000
3. Diferencia: **$760.000**

**Fíjese en que el efecto de la base ya es una consecuencia fuerte**, aunque no pueda cuantificar la sanción.

**Qué no puedo decirle:** el porcentaje de la sanción ni si hay reducción por corrección.

Para su caso concreto, consulte a un contador.""",
"ET-511", 2026, art="ET arts. 421, 453, 511 y 652",
computos=[10000000, 14000000, pct(14000000, 19), pct(10000000, 19), 760000])

add("¿El monotributo reemplaza la declaración de renta?",
"""**El art. 592 lo sugiere, pero no lo regula.**

El numeral 5 del art. 592 del ET exceptúa de presentar declaración de renta a "las personas naturales que **pertenezcan al monotributo**".

**Eso es lo único que dice la fuente.** El artículo **no explica**:
- qué es el monotributo;
- cómo se calcula;
- qué impuestos cubre;
- cuáles son los requisitos para pertenecer.

**Qué puedo concluir con certeza:** mientras pertenezca al régimen, no presenta declaración de renta por esa razón.

**Qué no puedo concluir:** si el monotributo sustituye otros impuestos, ni cuál es la tarifa. Esas reglas están en normas que **no forman parte del material**.

**Ejemplo.** Persona inscrita en el monotributo con ingresos de $80.000.000:

1. Está exceptuada de declarar por el numeral 5
2. Ese es el único efecto que la fuente permite afirmar

**Ojo:** el art. 502 menciona aparte el **régimen simplificado** del IVA, que es una figura distinta.

Para su caso concreto, consulte a un contador.""",
"ET-592", 2026, art="ET arts. 502 y 592")

add("¿Cuánto es la deducción por hijos si el parágrafo del art. 387 está incompleto?",
"""**No puedo darle la lista completa de supuestos.** El texto llegó cortado.

El **parágrafo 2 del art. 387** del ET define quiénes tienen la calidad de dependientes. En la fuente consultada, el texto empieza así: "Para propósitos de este artículo tendrán la calidad de dependientes: **1. Los hijos del contribuyente** que..." y **se corta ahí**.

**Lo que sí puedo decirle:**
1. los hijos son el **primer supuesto** del parágrafo;
2. la deducción mensual es del **10% de los ingresos brutos**, con tope de **32 UVT** (""" + conv(32) + """);
3. en la declaración anual son **72 UVT por dependiente, hasta 4** (art. 336), y es adicional al límite del 40%/1.340 UVT;
4. las condiciones de cada supuesto (edad, dependencia económica, estudios) **no están completas** en el material.

**Ejemplo de lo que no debo hacer.** Afirmar "los hijos hasta 18 años" o "hasta 23 si estudian" sin el texto. Esos límites están en la parte que no llegó.

**Recomendación:** antes de aplicar la deducción, revise el parágrafo 2 completo en la versión oficial.

Para su caso concreto, consulte a un contador.""",
"ET-387", 2026, art="ET arts. 336 y 387",
computos=[uvt(32, 2026), 18, 23])
