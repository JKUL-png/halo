# -*- coding: utf-8 -*-
"""Lote 15: retencion - agentes, responsabilidad y obligaciones formales (35 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("Consigné la retención 45 días después del plazo. ¿Por cuántos meses me cobran intereses?",
"""Por **dos meses**, no por uno y medio.

El art. 377 del ET: la no consignación dentro de los plazos **causa intereses de mora**, que se liquidan y pagan **por cada mes o fracción de mes calendario de retardo**, conforme al art. 634.

**La clave está en "o fracción".** Un retardo que entra en un mes calendario nuevo cuenta como mes completo.

**Ejemplo.** Vencimiento el 10 de marzo, consignación el 24 de abril:

1. Del 10 de marzo al 10 de abril: **1 mes** completo
2. Del 10 al 24 de abril: **fracción** de mes → cuenta como **1 mes** más
3. Total: **2 meses** de intereses

**Compare.** Si hubiera consignado el 8 de abril, el retardo sería de 29 días: 1 mes y una fracción de 0 días... en la práctica, un solo mes.

**Ojo:** los intereses **no reemplazan** la obligación. Se paga la retención **más** los intereses, y pueden sumarse sanciones por no declarar o declarar tarde (art. 382).

**Y la tasa:** el art. 377 remite al art. 634, que **no forma parte de la fuente consultada**.""",
"ET-377", 2026, art="ET arts. 377, 382 y 634")

add("¿Qué pasa si declaro la retención pero no la consigno?",
"""Son **dos obligaciones distintas** y cumplir una no cubre la otra.

**Declarar (art. 382):** los agentes deben presentar **declaración mensual** de las retenciones que **debieron efectuar** durante el mes, conforme a los arts. 604 a 606.

**Consignar (art. 376):** deben **consignar el valor retenido** en los lugares y dentro de los plazos que señale el Gobierno Nacional.

**Si declara y no consigna:**
1. la declaración existe y genera la obligación de pago;
2. la falta de consignación **causa intereses de mora** por cada mes o fracción (art. 377);
3. la DIAN puede cobrar por la vía coactiva.

**Ejemplo.** Retención de $5.000.000 declarada en marzo y no consignada:

1. La obligación está declarada: $5.000.000
2. Corren intereses desde el vencimiento
3. No hay sanción por no declarar, pero sí por no pagar

**Ojo:** el art. 372 agrega que, efectuada la retención, **el agente es el único responsable ante el fisco** por ese importe, salvo los casos de solidaridad.""",
"ET-382", 2026, art="ET arts. 372, 376, 377, 382 y 604",
computos=[5000000])

add("Si consigno pero no declaro, ¿estoy en regla?",
"""**No.** Declarar y consignar son obligaciones autónomas.

El art. 382 del ET exige **declaración mensual** de las retenciones que debieron efectuarse, conforme a los arts. 604 a 606. Y el art. 376 exige **consignar** lo retenido.

**Qué pasa si consigna y no declara:**
1. el pago queda registrado, pero sin la declaración que lo soporte;
2. hay **sanción por no declarar**, aunque el dinero ya esté consignado;
3. la DIAN puede requerir la declaración y aplicarla de oficio.

**Ejemplo.** Consignación de $3.000.000 en abril sin presentar la declaración de ese mes:

1. El dinero está, pero la declaración falta
2. Aplica la sanción por no declarar
3. La consignación no subsana la omisión

**Ojo con el alcance del art. 382:** la declaración es de las retenciones que **debieron efectuar**, no solo de las que efectivamente practicaron. Si no retuvo, igual debe declarar y responder (art. 370).""",
"ET-382", 2026, art="ET arts. 370, 376 y 382", computos=[3000000])

add("¿Qué debe contener el certificado de retenciones por honorarios?",
"""El art. 381 del ET enumera el contenido.

Cuando se trate de conceptos **diferentes** de la relación laboral, los agentes retenedores deben expedir **anualmente** un certificado de retenciones que contenga, entre otros:

a) **año gravable** y **ciudad** donde se consignó la retención;
b) **apellidos y nombre o razón social y NIT del retenedor**;
c) **dirección** del agente retenedor;
d) **apellidos y nombre o razón social y NIT** de la persona o entidad a quien se le practicó la retención;
e) los demás datos que el artículo detalla.

**Ejemplo.** Un contador independiente que recibió honorarios de tres empresas durante 2026 debe recibir **tres certificados**, uno por cada retenedor, con esos datos.

**Para qué sirve.** Es el soporte para:
- imputar la retención en la declaración (art. 373);
- acreditarla en una liquidación oficial (art. 374).

**Ojo:** el certificado del art. 381 es **distinto** del de ingresos y retenciones del art. 378 (ese es para asalariados) y del de iniciación/terminación del art. 378-1.""",
"ET-381", 2026, art="ET arts. 373, 374, 378, 378-1 y 381")

add("Contraté a alguien por tres meses. ¿Debo expedirle algún certificado especial?",
"""**Sí: uno de iniciación y otro de terminación.**

El art. 378-1 del ET: toda persona jurídica o entidad **empleadora o contratante de servicios personales** deberá expedir un **certificado de iniciación o terminación** de cada una de las relaciones laborales o legales y reglamentarias, y/o de **prestación de servicios**, que se inicien o terminen en el respectivo período gravable.

**Y precisa:** el certificado expedido en la fecha de iniciación o terminación **debe entregarse al empleado** o a la persona indicada.

**Ejemplo.** Contrato de prestación de servicios del 1 de febrero al 30 de abril de 2026:

1. Certificado de **iniciación**: al comenzar la relación
2. Certificado de **terminación**: al finalizar
3. Además, el certificado anual del art. 381 por las retenciones practicadas

**Diferencia con el art. 378.** Ese es el certificado **anual** de ingresos y retenciones para **asalariados**. El art. 378-1 cubre los **eventos de inicio o fin**, aunque no coincidan con el cierre del año.

**Ojo:** aplica también a **contratantes de servicios personales**, no solo a empleadores con nómina.""",
"ET-378-1", 2026, art="ET arts. 378, 378-1 y 381")

add("El asalariado no declarante puso datos falsos en el formato. ¿Quién responde?",
"""**Él**, porque firmó garantizando la veracidad.

El art. 380 del ET: los asalariados no declarantes suministran en el formato, entre otros, el **monto de otros ingresos** de fuentes distintas a la relación laboral y la retención practicada por esos conceptos. Y deben **garantizar con su firma** que la información consignada es **verdadera**.

**Qué cubre esa firma.** Traslada al trabajador la responsabilidad por la exactitud de **esos datos**, que el empleador no puede verificar.

**Ejemplo.** Empleado que declara $2.000.000 de otros ingresos cuando recibió $20.000.000:

1. El empleador certificó lo que le informaron
2. La firma del trabajador respalda la declaración
3. La inexactitud es responsabilidad del trabajador

**Ojo con el alcance.** La firma no exime al retenedor de sus propias obligaciones: si el empleador conocía la falsedad o debía conocerla, su posición es distinta.

**Y el art. 594:** para el asalariado no declarante, el certificado **reemplaza la declaración**. Por eso un dato falso allí tiene el mismo efecto que una declaración inexacta.""",
"ET-380", 2026, art="ET arts. 379, 380 y 594", computos=[2000000, 20000000])
add("¿Qué pasa si la DIAN no acepta el certificado que me dio el retenedor?",
"""El certificado es el medio de acreditación, y su contenido está regulado.

El art. 374 del ET: el impuesto retenido será **acreditado a cada contribuyente en la liquidación oficial** con base en el **certificado que le haya expedido el retenedor**.

**Y el art. 379** fija el contenido mínimo: formulario diligenciado, año gravable y ciudad, datos del asalariado (apellidos, nombres, cédula o NIT), datos del agente retenedor (razón social, NIT, dirección) y el valor de los pagos o abonos efectuados.

**Si el certificado está incompleto:**
1. la acreditación queda débil;
2. conviene pedir al retenedor uno corregido;
3. los **desprendibles de nómina** y los comprobantes de pago sirven como soporte complementario.

**Ejemplo.** Certificado sin NIT del retenedor: no cumple el literal f) del art. 379, y la acreditación puede cuestionarse.

**Ojo:** el certificado no es un favor del empleador; es una **obligación** del art. 378. Si no lo expide, puede requerirse a la DIAN para que lo exija.""",
"ET-374", 2026, art="ET arts. 374, 378 y 379")

add("¿La retención se puede imputar en la declaración de renta del año siguiente?",
"""Se imputa en la declaración del **año en que se practicó**, no en la del siguiente.

El art. 373 del ET: en las respectivas **liquidaciones privadas** los contribuyentes **deducirán del total del impuesto sobre la renta y complementarios el valor del impuesto que les haya sido retenido**.

**Y el art. 374:** en la liquidación **oficial** del impuesto sobre la renta del **correspondiente año gravable**, con base en el certificado.

**Ejemplo.** Retenciones practicadas durante 2026:

1. Se imputan en la declaración de renta de **2026**
2. Se acreditan con los certificados del art. 381
3. No se trasladan a la declaración de 2027

**Qué pasa si no las imputa ese año.** Se pierden: no hay norma que permita arrastrarlas.

**Ojo con el IVA, que sí tiene plazo.** El art. 484-1 permite imputar la retención de IVA en el período en que se practicó **o en cualquiera de los dos períodos fiscales inmediatamente siguientes**. En renta no existe esa flexibilidad.""",
"ET-373", 2026, art="ET arts. 373, 374 y 484-1")

add("Si me retuvieron más que el impuesto que debía, ¿me devuelven?",
"""Queda un **saldo a favor**, que se maneja según las reglas de compensación o devolución.

El art. 373 del ET: en la liquidación privada se **deduce del total del impuesto** el valor retenido. "La diferencia que resulte será pagada en la proporción y dentro de los términos ordinarios señalados para el pago de la liquidación privada."

**Si las retenciones superan el impuesto**, la diferencia es **saldo a favor**, no un pago.

**Ejemplo.**

1. Impuesto de renta determinado: $6.000.000
2. Retenciones del año: $9.500.000
3. Saldo a favor: **$3.500.000**

**Cómo se recupera.** Según el régimen de compensación o devolución que aplique. Ese procedimiento **no está en la fuente consultada**, así que aquí solo se identifica la existencia del saldo.

**Por qué puede pasar.** Un trabajador con retención mensual calculada sobre un salario alto que luego tiene deducciones grandes, o un independiente al que le retuvieron el 10% y termina con renta líquida baja.

**Ojo:** el saldo a favor no se pierde, pero tampoco se devuelve automáticamente: hay que solicitarlo.""",
"ET-373", 2026, art="ET arts. 373 y 374",
computos=[6000000, 9500000, 3500000])

add("¿Qué pasa si la DIAN cobra la retención al beneficiario y no al agente?",
"""No debería: efectuada la retención, **el agente es el único responsable ante el fisco**.

El art. 372 del ET: efectuada la retención o percepción, **el agente es el único responsable ante el Fisco por el importe retenido o percibido**, **salvo** en los casos de responsabilidad solidaria que el artículo enumera.

**El principal caso de solidaridad:** cuando haya **vinculación económica** entre retenedor y contribuyente. Y precisa: existe tal vinculación entre las **sociedades de responsabilidad limitada y asimiladas y sus socios o copartícipes**. En los demás casos, cuando se configure la vinculación en los términos del artículo.

**Ejemplo.** Una sociedad limitada retiene a su socio y no consigna:

1. La sociedad responde como agente
2. Por la vinculación económica, el socio puede ser responsable solidario
3. La DIAN puede cobrar a cualquiera de los dos

**Qué protege la regla general.** Si no hay solidaridad, el beneficiario que ya sufrió el descuento no puede ser cobrado otra vez: el problema es del agente.

**Ojo:** el art. 370 regula el caso contrario (no se efectuó la retención), donde el agente responde por lo que debió retener, con derecho de reembolso.""",
"ET-372", 2026, art="ET arts. 370 y 372")

add("Una sociedad limitada no consignó la retención de su socio. ¿Quién paga?",
"""**Ambos pueden ser cobrados**: hay solidaridad por vinculación económica.

El art. 372 del ET: efectuada la retención, el agente es el único responsable ante el fisco, **salvo** los casos de solidaridad. Y el literal a) del artículo menciona expresamente: "Cuando haya **vinculación económica** entre retenedor y contribuyente. Para este efecto, **existe tal vinculación entre las sociedades de responsabilidad limitada y asimiladas y sus socios o copartícipes**".

**Fíjese en la precisión.** No hay que demostrar la vinculación en abstracto: la ley la **presume** para las sociedades limitadas y sus socios.

**Ejemplo.** Sociedad limitada que retiene $4.000.000 al socio y no consigna:

1. La sociedad responde como agente retenedor
2. El socio responde solidariamente
3. La DIAN puede cobrar a cualquiera, y luego el que pague repite

**Ojo:** la solidaridad es por el **importe retenido**, no solo por sanciones. Es más amplia que la del art. 371, que se limita a las sanciones.

**Y si la sociedad fuera anónima**, habría que analizar si se configura vinculación en los términos generales del artículo.""",
"ET-372", 2026, art="ET arts. 371 y 372", computos=[4000000])

add("¿Cuáles son los dos requisitos para ser agente de retención?",
"""**Intervenir** en la operación y que exista **mandato legal expreso**.

El art. 368 del ET define a los agentes como las entidades y personas que "**por sus funciones intervengan** en actos u operaciones en los cuales deben, **por expresa disposición legal**, efectuar la retención o percepción del tributo correspondiente".

**Requisito 1 — intervención.** El agente tiene que participar en la operación. Por eso el art. 393 designa a la **Bolsa** en las comisiones bursátiles: interviene en la transacción.

**Requisito 2 — mandato legal.** No basta con intervenir: tiene que haber una norma que obligue. Por eso el art. 375 insiste en "por expresa disposición legal".

**Ejemplo.** Un particular que le compra un servicio a otro particular:

1. Interviene en la operación ✓
2. No hay norma que lo obligue a retener ✗
3. **No es agente**

**Y el caso contrario.** Una empresa grande que no está en ninguna lista del Estatuto: no es agente solo por su tamaño.

**Ojo:** el art. 368-2 crea un supuesto para personas naturales comerciantes con más de 30.000 UVT. Ahí el mandato legal está en ese artículo.""",
"ET-368", 2026, art="ET arts. 368, 368-2, 375 y 393")

add("¿Los pagos a una entidad sin ánimo de lucro están sujetos a retención?",
"""**Depende de si es no contribuyente declarante o no declarante.**

El art. 369 del ET exceptúa de retención los pagos o abonos en cuenta a:
- **a)** los **no contribuyentes no declarantes** del art. 22;
- **b)** las **entidades no contribuyentes declarantes** del art. 23;
- **c)** las entidades **intervenidas por la Superintendencia de Servicios Públicos Domiciliarios**. En este caso tampoco hay lugar a autorretención por renta.

**Es decir:** la exclusión no depende de "ser sin ánimo de lucro", sino de la **calificación tributaria** de la entidad (arts. 22 o 23).

**Ejemplo.** Pago a una fundación calificada como no contribuyente declarante (art. 23): **no hay retención**.

**Y si la entidad no tiene esa calificación**, el pago sigue la regla general del concepto.

**Ojo:** los arts. 22 y 23 **no forman parte de la fuente consultada**, así que aquí se identifica la remisión, no los requisitos para estar en cada categoría.

**Y hay dos exclusiones más en el mismo art. 369:** los pagos exentos por disposición especial en cabeza del beneficiario, y los que ya están sujetos a retención por otros conceptos.""",
"ET-369", 2026, art="ET arts. 22, 23 y 369")

add("¿Las transacciones de la Bolsa de Energía tienen retención?",
"""**No, en ningún caso.**

El parágrafo del art. 369 del ET lo dice de forma categórica: "Las transacciones realizadas a través de la **Bolsa de Energía** **en ningún caso** están sometidas a retención en la fuente."

**Qué implica.** Es una exclusión absoluta para ese canal: no hay retención por renta sobre esas transacciones.

**Ejemplo.** Una empresa genera energía y vende a través de la Bolsa de Energía: los pagos que recibe por esas transacciones no soportan retención.

**Cómo se distingue de otras exclusiones del artículo.** Las del numeral 1 dependen del **sujeto** (entidades de los arts. 22 y 23, intervenidas); esta depende del **canal** por el que se realiza la operación.

**Ojo:** la exclusión es para las transacciones **a través de la Bolsa de Energía**. Una venta de energía por contrato bilateral no queda cubierta por este parágrafo; habría que analizar el concepto y el sujeto.

**Y no confundir con el art. 393:** allí la Bolsa (de valores) **sí** actúa como agente de retención en comisiones bursátiles. Son bolsas y supuestos distintos.""",
"ET-369", 2026, art="ET arts. 369 y 393")

add("Una empresa de servicios públicos intervenida me paga. ¿Me retienen?",
"""**No.** El literal c) del numeral 1 del art. 369 del ET exceptúa esos pagos.

El texto exceptúa los pagos o abonos en cuenta a "las entidades que se encuentren **intervenidas por la Superintendencia de Servicios Públicos Domiciliarios**". Y agrega: "Tampoco habrá lugar a la **autorretención** en la fuente a título de impuesto sobre la renta."

**Dos efectos:**
1. no se le practica retención por los pagos que recibe;
2. no está obligada a autorretenerse por renta.

**Ejemplo.** Una empresa de acueducto bajo intervención de la Superintendencia que contrata servicios: al pagarle, no se le retiene.

**Ojo con el alcance.** La exclusión cobija a la **entidad intervenida**. Los pagos que **ella** hace a sus proveedores siguen las reglas generales: si es agente por el concepto, debe retener.

**Y cuidado con el IVA.** El art. 369 es de **retención en la fuente por renta**. La retención de IVA tiene su propio régimen (arts. 437-1 y 437-2) y no se ve afectada por este artículo.""",
"ET-369", 2026, art="ET arts. 369, 437-1 y 437-2")

add("Si el pago ya tiene retención por otro concepto, ¿me retienen otra vez?",
"""**No.** El numeral 3 del art. 369 del ET exceptúa "los pagos o abonos en cuenta respecto de los cuales **deba hacerse retención en la fuente, en virtud de disposiciones especiales, por otros conceptos**".

**Qué evita.** La doble retención sobre un mismo pago.

**Ejemplo.** Un pago que ya está sujeto a retención por una disposición especial: no se le aplica además la retención general del concepto.

**Cómo se razona.** Primero se identifica si hay una norma especial que ya ordena retener sobre ese pago. Si la hay, esa manda y no se acumula otra.

**Ojo con la lectura.** La exclusión es para pagos que **ya** soportan retención por **otro concepto** en virtud de disposiciones especiales. No es una patente para dejar de retener: si no hay norma especial aplicable, se retiene por la regla general.

**Y hay otra exclusión en el mismo artículo:** los pagos **exentos** por disposición especial en cabeza del beneficiario (numeral 2).""",
"ET-369", 2026, art="ET arts. 369 y 415")

add("¿Para qué existe la retención si el impuesto se paga igual?",
"""Para **anticipar el recaudo** dentro del mismo año en que se causa.

El art. 367 del ET: la retención tiene por objeto "conseguir en forma gradual que el impuesto se recaude **en lo posible dentro del mismo ejercicio gravable** en que se cause".

**La diferencia con el pago directo.** Sin retención, el impuesto se recauda meses después, cuando el contribuyente declara. Con retención, se recauda **mes a mes**, en la fuente del pago.

**Y no es un impuesto adicional.** El art. 373 permite deducirla del total del impuesto en la liquidación privada. Quien la soporta la recupera.

**Ejemplo.** Un profesional con impuesto anual de $20.000.000 y retenciones de $12.000.000:

1. Ya pagó $12.000.000 durante el año, mes a mes
2. Al declarar, solo paga la diferencia: **$8.000.000**

**Ojo:** para el agente, la retención no es un costo: es una suma que recauda por cuenta del Estado y debe consignar (art. 376). Si no lo hace, responde él (art. 372).""",
"ET-367", 2026, art="ET arts. 367, 372, 373 y 376",
computos=[20000000, 12000000, 8000000])

add("¿Quién puede crear una retención nueva y con qué límite?",
"""**El Gobierno nacional**, con un techo del **3%**.

El art. 365 del ET: el Gobierno **podrá establecer retenciones** para facilitar, acelerar y asegurar el recaudo de renta, y **determinará los porcentajes** considerando la cuantía de los pagos, las tarifas vigentes y los cambios legislativos que incidan en ellas.

**Y el art. 366** pone el límite: sin perjuicio de las retenciones vigentes al 27 de diciembre de 1984, el Gobierno podrá establecer retenciones sobre pagos **susceptibles de constituir ingreso tributario**, que hagan **personas jurídicas y sociedades de hecho**, y "los porcentajes de retención **no podrán exceder del tres por ciento (3%)** del respectivo pago o abono en cuenta".

**Ejemplo.** Pago de $20.000.000 por un concepto cubierto por una retención nueva: la retención máxima sería $600.000.

**Dos precisiones:**
1. el 3% es un **techo de la facultad**, no una tarifa aplicable por defecto;
2. el sujeto que paga debe ser persona jurídica o sociedad de hecho.

**Ojo:** el art. 392 tiene techos propios más altos (20% en honorarios, 15% en servicios no profesionales). Son normas distintas y no se cruzan.""",
"ET-365", 2026, art="ET arts. 365, 366 y 392",
computos=[20000000, pct(20000000, 3)])

add("¿El arrendamiento financiero tiene tratamiento especial en retención?",
"""**Sí: el mismo de los rendimientos financieros.**

El art. 366-2 del ET: "Los ingresos por concepto del servicio de **arrendamiento financiero**, tendrán el **mismo tratamiento en materia de retención en la fuente**, que se aplique a los **rendimientos financieros**".

**Qué significa.** El componente financiero del leasing se trata como rendimiento financiero, con la tarifa que el Gobierno fije para ese concepto (art. 395).

**Ejemplo.** Canon de leasing con componente financiero de $12.000.000:

1. Se trata como rendimiento financiero
2. Se aplica la tarifa vigente para ese concepto
3. No se aplica la tarifa de arrendamiento del art. 392

**Ojo con un caso distinto.** El art. 408 tiene una tarifa especial del **1%** para **leasing de naves, helicópteros y aerodinos** celebrado con empresas extranjeras sin domicilio en Colombia. Ese es un supuesto de **pago al exterior**, distinto del leasing interno.

**Y el art. 366-2** también sirve de puente general: a falta de normas específicas, las retenciones se rigen por los libros Segundo y Quinto del Estatuto.""",
"ET-366-2", 2026, art="ET arts. 366-2, 395, 408 y 392",
computos=[12000000])

add("¿Un consorcio sin personería jurídica puede ser agente de retención?",
"""**Sí.** El art. 368 del ET lo nombra expresamente.

La lista del artículo incluye: entidades de derecho público, fondos de inversión, fondos de valores, fondos de pensiones, **consorcios**, comunidades organizadas, **uniones temporales** y las demás personas naturales o jurídicas, **sucesiones ilíquidas** y **sociedades de hecho**, que por sus funciones intervengan en las operaciones.

**Fíjese en que varias de esas figuras no tienen personería jurídica propia.** El artículo las incluye igual.

**Ejemplo.** Un consorcio que ejecuta una obra y contrata consultoría:

1. Es agente por estar en la lista
2. Retiene sobre el pago de honorarios (art. 392)
3. Declara y consigna (arts. 376 y 382)

**Ojo con la responsabilidad.** El art. 371 prevé solidaridad entre la persona natural encargada de retener y "el dueño de la empresa si esta carece de personería jurídica". Esa regla es especialmente relevante para consorcios y uniones temporales.

**Y el art. 372** agrega solidaridad por vinculación económica, con mención expresa de las sociedades de responsabilidad limitada y sus socios.""",
"ET-368", 2026, art="ET arts. 368, 371 y 372")

add("¿Una sucesión ilíquida debe retener?",
"""**Sí, si interviene en la operación y hay norma que la obligue.**

El art. 368 del ET incluye a las **sucesiones ilíquidas** en la lista de agentes de retención.

**Los dos requisitos siguen aplicando:**
1. que **intervenga** en el acto u operación;
2. que exista **expresa disposición legal** que ordene retener.

**Ejemplo.** Sucesión ilíquida que arrienda un inmueble del causante y recibe cánones:

1. Recibe pagos por arrendamiento
2. Si paga servicios u honorarios, debe retener por esos conceptos
3. Declara y consigna como cualquier agente

**Ojo con la confusión frecuente.** Que la sucesión sea agente **no significa** que los pagos que recibe estén exentos. La sucesión es contribuyente por las rentas que genera el patrimonio del causante.

**Y en dividendos:** el art. 342 incluye a las **sucesiones ilíquidas de causantes que al momento de su muerte eran residentes** en la cédula de dividendos, y el art. 389 las menciona para retención cuando el causante era extranjero no residente.""",
"ET-368", 2026, art="ET arts. 342, 368 y 389")

add("¿Los fondos de inversión retienen a los inversionistas?",
"""**Sí**, al distribuir los ingresos.

El art. 368-1 del ET: los **fondos** del art. 23-1, o las **sociedades que los administren**, o las **entidades financieras que realicen pagos a los inversionistas** —según lo establezca el Gobierno nacional— **efectuarán la retención en la fuente** que corresponda a los ingresos que distribuyan entre los suscriptores o partícipes, **al momento del pago**.

**La salvedad:** excepto en los casos en los que **no se admita el diferimiento del ingreso**.

**Ejemplo.** Fondo de inversión que distribuye $8.000.000 de rendimientos:

1. La retención se practica al momento del pago
2. La tarifa corresponde al concepto (rendimientos financieros)
3. El fondo es el agente

**Y el art. 368** incluye a los **fondos de inversión, fondos de valores y fondos de pensiones de jubilación e invalidez** en la lista de agentes.

**Ojo:** la retención se practica **en la distribución**, no en la declaración del inversionista. Y el inversionista la imputa después (art. 373).""",
"ET-368-1", 2026, art="ET arts. 23-1, 368 y 368-1",
computos=[8000000])

add("¿Qué pasa si el agente retiene pero el beneficiario no declara?",
"""Son responsabilidades **independientes**.

**El agente** cumplió si retuvo, consignó y declaró (arts. 372, 376 y 382). Con eso queda cubierto ante el fisco por ese importe.

**El beneficiario** sigue obligado a declarar sus ingresos, si está obligado a hacerlo (art. 592). La retención es un **anticipo**, no una declaración.

**Ejemplo.** Profesional al que le retuvieron $12.000.000 durante 2026:

1. El agente está en regla
2. El profesional debe declarar si supera los topes del art. 592
3. En la declaración imputa los $12.000.000 (art. 373)

**Qué pasa si el beneficiario no declara.** La DIAN puede requerirlo; el hecho de que le hayan retenido no lo exonera.

**Ojo con una excepción real:** el art. 592, numeral 2, exceptúa de declarar a los **extranjeros sin residencia** cuando **toda** su renta estuvo sometida a las retenciones de los arts. 407 a 411 y se les practicó. Ahí la retención **sí** sustituye la declaración.""",
"ET-372", 2026, art="ET arts. 372, 373, 376, 382, 407 y 592",
computos=[12000000])

add("¿Cuánto tiempo debo conservar los certificados de retención?",
"""El Estatuto **no fija ese plazo** en los artículos entregados.

Lo que sí dicen las normas de la fuente:
- **art. 378**, parágrafo 1: el asalariado debe **conservar en su poder** los certificados de retención y **exhibirlos cuando la Administración lo requiera**;
- **art. 374**: la acreditación en la liquidación oficial se hace con base en el certificado;
- **art. 419**: en pagos al exterior, hay que **conservar el comprobante de consignación** de lo retenido.

**Qué implica.** Hay un deber de conservación y exhibición, pero el **plazo concreto** está en las normas de procedimiento (firmeza de las declaraciones, conservación de soportes), que **no forman parte de la fuente consultada**.

**Ejemplo.** Un requerimiento de la DIAN tres años después: si no tiene los certificados, la acreditación de esas retenciones queda débil.

**Recomendación práctica.** Conserve los certificados y los comprobantes de consignación mientras la declaración correspondiente no esté en firme, y preferiblemente más tiempo.

**Ojo:** no voy a inventar un número de años. El dato no está en el material entregado.""",
"ET-378", 2026, art="ET arts. 374, 378 y 419")

add("¿La retención que me practicaron sirve como prueba de mi ingreso?",
"""Sirve como **indicio**, no como prueba del ingreso.

El art. 374 del ET: el impuesto retenido se acredita en la liquidación oficial **con base en el certificado** del retenedor. Es decir, el certificado prueba **la retención**, no el monto total del ingreso.

**La diferencia importa.** El certificado del art. 379 incluye "el valor de los pagos o abonos efectuados", así que sirve para ambos fines, pero lo que acredita formalmente es la retención.

**Ejemplo.** Certificado que muestra $50.000.000 de pagos y $5.000.000 de retención:

1. La retención acreditada: $5.000.000
2. El ingreso declarado debe ser el real, no solo lo certificado
3. Si recibió otros pagos sin certificado, igual debe declararlos

**Ojo con el caso inverso.** Si la DIAN encuentra un certificado con pagos que usted no declaró, hay una inconsistencia: el certificado es información que el retenedor también reporta.

**Y el art. 380:** el asalariado no declarante declara allí sus otros ingresos, con firma de veracidad. Ese es el mecanismo para que el certificado refleje la realidad.""",
"ET-374", 2026, art="ET arts. 374, 379 y 380",
computos=[50000000, 5000000])

add("¿Qué pasa si el agente retiene de más por error?",
"""El exceso se corrige, y el beneficiario lo imputa igual.

**El beneficiario.** El art. 373 permite deducir del impuesto **el valor que le haya sido retenido**. Si le retuvieron de más, el exceso genera un **mayor saldo a favor**.

**El agente.** Debe corregir la declaración de retenciones del período. Ese procedimiento de corrección **no está en la fuente consultada**, así que aquí se identifica la necesidad, no el trámite.

**Ejemplo.** Retención del 10% aplicada donde correspondía el 6%:

1. Pago de $10.000.000
2. Retención correcta: $600.000
3. Retención practicada: $1.000.000
4. Exceso: **$400.000**, que el beneficiario imputa como mayor saldo a favor

**Ojo con el efecto en el beneficiario.** No pierde el dinero, pero sí sufre un problema de liquidez: le descontaron $400.000 de más hasta que lo recupere en la declaración.

**Y con la consignación.** Si el agente ya consignó el exceso, la corrección implica un saldo a favor en su propia declaración de retenciones.""",
"ET-373", 2026, art="ET arts. 373 y 382",
computos=[10000000, pct(10000000, 6), pct(10000000, 10), 400000])

add("¿El certificado de retenciones reemplaza la factura?",
"""**No.** Son documentos distintos con funciones distintas.

**La factura** soporta la operación: qué se vendió, a qué precio, con qué IVA. El art. 511 del ET obliga a los responsables de IVA a entregarla **por todas las operaciones**.

**El certificado de retenciones** (art. 381) soporta **la retención practicada**: año gravable, ciudad, datos del retenedor y del beneficiario, valores retenidos.

**Ejemplo.** Un servicio de $20.000.000 con retención del 10%:

1. **Factura:** soporta los $20.000.000 y el IVA si aplica
2. **Certificado:** soporta los $2.000.000 retenidos
3. Ninguno sustituye al otro

**Por qué importa.** En una fiscalización se piden ambos: sin factura, el ingreso y el IVA quedan cuestionados; sin certificado, la retención no se acredita (art. 374).

**Ojo:** el certificado se expide **anualmente** (art. 381), mientras la factura se expide **por cada operación**.""",
"ET-381", 2026, art="ET arts. 374, 381 y 511",
computos=[20000000, pct(20000000, 10)])

add("¿Puedo ser agente de retención sin saberlo?",
"""**Sí, y es más común de lo que parece.**

Hay supuestos que se activan por el **tipo de operación**, sin que la empresa lo busque:

- **art. 437-2, numeral 2:** los **grandes contribuyentes** son agentes de retención de IVA, **sean o no responsables** del IVA;
- **art. 368-2:** las personas naturales **comerciantes** que superaron **30.000 UVT** el año anterior;
- **art. 393:** la **Bolsa**, en comisiones bursátiles;
- **art. 437-4:** la **siderúrgica**, en chatarra;
- **art. 437-5:** la **tabacalera**, en tabaco;
- **art. 437-2, numeral 5:** las **emisoras de tarjetas** y entidades adquirentes.

**Ejemplo.** Un comerciante persona natural que en 2025 superó 30.000 UVT (""" + conv(30000) + """ en 2026) y no lo advirtió:

1. Desde 2026 debe retener sobre los conceptos de los arts. 392, 395 y 401
2. Si no lo hace, responde por lo que debió retener (art. 370)
3. Y puede haber solidaridad en las sanciones (art. 371)

**Ojo:** la ignorancia no exime. Conviene revisar cada año si la empresa o el comerciante entró en algún supuesto.""",
"ET-368-2", 2026, art="ET arts. 368-2, 370, 371, 393, 437-2, 437-4 y 437-5",
computos=[uvt(30000, 2026)])

add("¿Qué pasa si el beneficiario es una entidad del Estado?",
"""Si el **Estado paga**, es agente; si el **Estado recibe**, hay que mirar el art. 369.

**Cuando la entidad estatal paga:** el numeral 1 del art. 437-2 la hace agente de retención de **IVA**, y el art. 368 la incluye entre los agentes de **renta** ("entidades de derecho público").

**Cuando la entidad estatal recibe:** el art. 369, numeral 1, exceptúa de retención los pagos a los **no contribuyentes no declarantes** (art. 22) y a las **entidades no contribuyentes declarantes** (art. 23).

**Ejemplo.** Una alcaldía contrata un servicio:

1. Al pagar, **retiene** (agente)
2. Si la alcaldía recibe un pago por un servicio que presta, hay que ver si está en los arts. 22 o 23 para saber si se le retiene

**Ojo:** el art. 437-2, numeral 1, enumera con detalle: Nación, departamentos, distrito capital, distritos especiales, áreas metropolitanas, asociaciones de municipios, municipios, establecimientos públicos, empresas industriales y comerciales del Estado, sociedades de economía mixta con participación superior al 50%, y entidades descentralizadas.

**Y el art. 400** exceptúa de retención las escrituras de VIS, incluidas las de entidades públicas.""",
"ET-369", 2026, art="ET arts. 22, 23, 368, 369, 400 y 437-2")

add("¿La retención del art. 401 aplica a pagos que hace una persona natural?",
"""**No por ese artículo.** El art. 401 habla de pagos que hacen **personas jurídicas y sociedades de hecho**.

El texto: el Gobierno podrá establecer retenciones sobre los pagos o abonos en cuenta susceptibles de constituir ingreso tributario "que hagan **las personas jurídicas y las sociedades de hecho**".

**Qué significa.** Una persona natural **no comerciante** no es agente por el art. 401.

**La excepción:** el art. 368-2 extiende la calidad de agente a las **personas naturales comerciantes** que superaron **30.000 UVT** el año anterior, y lo hace sobre los conceptos de los **arts. 392, 395 y 401**. Es decir, sí incluye el art. 401.

**Ejemplo.** Comerciante persona natural con ingresos de $1.800.000.000 en 2025:

1. Supera el umbral de 30.000 UVT (""" + conv(30000) + """ en 2026)
2. Debe retener por los conceptos de los arts. 392, 395 y 401
3. A la tarifa del 3,5% cuando el beneficiario no esté obligado a declarar

**Ojo:** sin la calidad de comerciante con ese umbral, la persona natural no retiene por el art. 401.""",
"ET-401", 2026, art="ET arts. 368-2 y 401",
computos=[uvt(30000, 2026), 1800000000])

add("¿Qué pasa si retuve a quien no debía?",
"""Practicó una retención sin fundamento, y hay que corregirla.

**El beneficiario** sufre un descuento indebido. En su declaración puede imputarlo (art. 373), pero mientras tanto perdió liquidez.

**El agente** declaró y consignó una retención que no correspondía. Debe corregir la declaración de retenciones del período.

**Ejemplo.** Retención del 10% aplicada a un pago que estaba **excluido** por el art. 369:

1. Pago de $10.000.000
2. Retención practicada: $1.000.000 (indebida)
3. Hay que reversarla y corregir la declaración

**Cuándo suele pasar:**
- no verificar la calidad del beneficiario (arts. 22 o 23);
- no advertir una exclusión del art. 369;
- aplicar la tarifa de un concepto distinto.

**Ojo:** el art. 369 tiene tres exclusiones: entidades de los arts. 22 y 23 e intervenidas (numeral 1), pagos exentos por disposición especial (numeral 2) y pagos ya sujetos a retención por otros conceptos (numeral 3). Y el parágrafo excluye la Bolsa de Energía.

**Recomendación:** verifique esas causales **antes** de pagar, no después.""",
"ET-369", 2026, art="ET arts. 22, 23, 369 y 373",
computos=[10000000, pct(10000000, 10)])

add("¿El agente puede retener sobre un pago que aún no ha hecho?",
"""**No.** La retención se practica **al pagar o abonar en cuenta**.

El art. 375 del ET obliga a efectuar la retención a los agentes "que por sus funciones intervengan en actos u operaciones" en los que deban retener. Y el art. 401 habla de "pagos o abonos en cuenta".

**Y hay una regla explícita en IVA que confirma la lógica:** el art. 437-1 dispone que la retención "deberá practicarse en el momento en que se realice el **pago o abono en cuenta**, lo que ocurra primero".

**Ejemplo.** Factura recibida en marzo, pagada en mayo:

1. La retención se practica en **mayo**, al pagar
2. No en marzo, cuando llegó la factura
3. Ni al causar el gasto contablemente

**Ojo con el "abono en cuenta".** Es un concepto amplio: puede haber retención antes del desembolso si se acredita en cuenta el valor.

**Y con la causación del IVA:** son momentos distintos. El IVA se causa con la factura (art. 429); la retención se practica con el pago.""",
"ET-375", 2026, art="ET arts. 375, 401, 429 y 437-1")

add("¿Qué pasa si la retención se consigna a un tercero por error?",
"""No se acredita al beneficiario, y hay que corregir.

El art. 376 del ET exige consignar el valor retenido **en los lugares y dentro de los plazos** que señale el Gobierno. Y el art. 394, para arrendamientos con intermediación, precisa que la consignación se hace **a nombre del beneficiario**.

**Por qué importa el nombre.** La retención se asocia al **NIT** del beneficiario. Si se consigna a nombre de otro, ese otro aparece con una retención que no le corresponde, y el beneficiario real queda sin soporte.

**Ejemplo.** Arriendo administrado por inmobiliaria:

1. Retención de $400.000 sobre un canon de $5.000.000
2. Si se consigna a nombre de la inmobiliaria, el arrendador no la puede acreditar
3. Hay que corregir y consignar a nombre del arrendador

**Cómo se corrige.** Con el procedimiento de corrección de la declaración de retenciones, que **no está en la fuente consultada**.

**Ojo:** el art. 394 exige además que quien recibe el pago **expida un certificado** con el nombre y NIT del beneficiario. Ese certificado es el que permite hacer la consignación correcta.""",
"ET-376", 2026, art="ET arts. 376 y 394", computos=[5000000, 400000])

add("¿Puedo autorretenerme en vez de que me retengan?",
"""**Sí, pero requiere autorización de la DIAN.**

El parágrafo 1 del art. 368 del ET: radica en el **Director de Impuestos y Aduanas Nacionales** la competencia para **autorizar o designar** a las personas o entidades que deberán actuar como **autorretenedores**, y para **suspender la autorización** cuando a su juicio no se garantice el pago de los valores autorretenidos.

**Qué implica.** No es una elección libre del contribuyente: hay una autorización administrativa de por medio.

**Ejemplo.** Sociedad autorizada como autorretenedora:

1. Sus clientes le pagan sin retener
2. Ella calcula la autorretención sobre sus propios ingresos
3. La consigna y declara (arts. 376 y 382)

**Y el art. 369, literal c)** menciona la autorretención al exceptuar a las entidades intervenidas por la Superintendencia de Servicios Públicos: "tampoco habrá lugar a la **autorretención** en la fuente a título de impuesto sobre la renta".

**Ojo:** la suspensión de la autorización opera cuando no se garantiza el pago. Si le suspenden la autorización, sus clientes vuelven a retenerle.""",
"ET-368", 2026, art="ET arts. 368, 369, 376 y 382")

add("¿Qué pasa si mi cliente no me retiene y yo tampoco declaro ese ingreso?",
"""Es una **omisión de ingreso**, y la falta de retención no la justifica.

**El cliente** responde ante la DIAN por lo que debió retener (art. 370), sin perjuicio de su derecho de reembolso.

**Usted** sigue obligado a declarar el ingreso, porque la retención es un **anticipo** (art. 367), no la causa del ingreso.

**Ejemplo.** Honorarios de $40.000.000 sin retención y sin declarar:

1. El cliente debe responder por los $4.000.000 que debió retener
2. Usted omitió $40.000.000 de ingresos
3. La omisión genera sanción e intereses por su cuenta

**Cómo se detecta.** El retenedor reporta los pagos en sus declaraciones y certificados (arts. 379 y 381). Un cruce entre lo reportado por el pagador y lo declarado por el beneficiario revela la inconsistencia.

**Ojo:** declarar el ingreso no lo perjudica: puede imputar deducciones y, si le retuvieron, la retención (art. 373). Lo que sí lo perjudica es omitirlo.""",
"ET-370", 2026, art="ET arts. 367, 370, 373, 379 y 381",
computos=[40000000, pct(40000000, 10)])
