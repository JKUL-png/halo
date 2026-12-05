# -*- coding: utf-8 -*-
"""Lote 5: retencion en la fuente - agentes y obligaciones formales (30 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Para qué existe la retención en la fuente?",
"""Para **anticipar el recaudo del impuesto dentro del mismo año en que se causa**.

El art. 367 del ET lo dice en una sola frase: la retención en la fuente tiene por objeto **conseguir en forma gradual que el impuesto se recaude en lo posible dentro del mismo ejercicio gravable en que se cause**.

**Qué implica.** La retención no es un impuesto distinto ni un costo: es un **pago anticipado** del impuesto de renta del beneficiario. Por eso el art. 373 permite deducirla del total del impuesto en la liquidación privada.

**Ejemplo.** Un proveedor al que le retienen $300.000 durante 2026 no "pierde" ese dinero: lo imputa contra el impuesto de renta que le corresponda por ese año.

**Dos consecuencias prácticas:**
1. quien retiene actúa como recaudador por cuenta del Estado;
2. quien soporta la retención debe conservar el certificado (art. 374) para poder acreditarla.""",
"ET-367", 2026)

add("¿Quién puede crear retenciones en la fuente?",
"""**El Gobierno nacional, por facultad legal**, no cualquier entidad.

El art. 365 del ET: el Gobierno nacional **podrá establecer retenciones en la fuente** con el fin de facilitar, acelerar y asegurar el recaudo del impuesto sobre la renta y complementarios, y **determinará los porcentajes** tomando en cuenta:

- la **cuantía** de los pagos o abonos en cuenta;
- las **tarifas del impuesto vigentes**;
- los **cambios legislativos** que incidan en esas tarifas.

Y precisa que esos valores se tendrán como **buena cuenta o anticipo**.

**Qué significa para el contribuyente.** Las tarifas de retención que no están en el Estatuto (por ejemplo, las de servicios para obligados a declarar) viven en decretos, no en la ley. Por eso un artículo del ET puede remitir "a la tarifa que señale el Gobierno" sin dar el porcentaje.

**Límite.** La facultad no es libre: el propio Estatuto pone techos en varios artículos (20% en honorarios, 15% en servicios no profesionales, 30% en ingresos del exterior, entre otros).""",
"ET-365", 2026, art="ET arts. 365 y 392")

add("¿Cuál es el límite cuando el Gobierno crea una retención nueva?",
"""El **3% del respectivo pago o abono en cuenta**.

El art. 366 del ET: sin perjuicio de las retenciones vigentes al 27 de diciembre de 1984, el Gobierno podrá establecer retenciones en la fuente sobre pagos o abonos en cuenta **susceptibles de constituir ingreso tributario** para el contribuyente de renta, que hagan las **personas jurídicas y las sociedades de hecho**. Y fija el techo: los porcentajes **no podrán exceder del tres por ciento (3%)** del respectivo pago o abono en cuenta.

**Dos precisiones:**
1. la facultad se refiere a pagos que **puedan ser ingreso gravable** del beneficiario;
2. el sujeto que paga es una **persona jurídica** o una **sociedad de hecho**.

**Ejemplo.** Pago de $10.000.000 por un concepto cubierto por una retención nueva: la retención máxima sería $10.000.000 × 3% = **$300.000**.

**Ojo:** este 3% es un techo para retenciones nuevas creadas por esa vía, no una tarifa general aplicable a todos los pagos.""",
"ET-366", 2026, computos=[pct(10000000, 3)])

add("¿Hay un límite para la retención sobre pagos del exterior?",
"""**Sí: 30%.**

El art. 366-1 del ET: sin perjuicio de las retenciones ya consagradas, el Gobierno Nacional podrá señalar porcentajes de retención **no superiores al treinta por ciento (30%)** del respectivo pago o abono en cuenta, cuando se trate de **ingresos constitutivos de renta o ganancia ocasional provenientes del exterior en moneda extranjera**, independientemente de la clase de beneficiario.

**Ejemplo.** Pago de $100.000.000 por un ingreso del exterior: la retención máxima que podría fijarse sería $100.000.000 × 30% = **$30.000.000**.

**Cómo se relaciona con las tarifas concretas.** El art. 408 del ET tiene tarifas específicas para pagos al exterior (20% para consultorías y servicios técnicos, 33% para administración o dirección, 10% para presencia económica significativa, entre otras). Este 30% es el techo de la facultad, no una tarifa que se aplique por defecto.

**Ojo:** hay pagos al exterior que no están sujetos a retención, como los de la Nación por deuda externa (art. 416).""",
"ET-366-1", 2026, art="ET arts. 366-1, 408 y 416", computos=[pct(100000000, 30)])

add("Si una retención nueva no tiene reglas propias, ¿qué normas se aplican?",
"""Las de los **libros Segundo y Quinto del Estatuto Tributario**, en lo pertinente.

El art. 366-2 del ET: **a falta de normas específicas**, a las retenciones que se establezcan con base en las autorizaciones del Estatuto les serán aplicables, en lo pertinente, las disposiciones de esos dos libros.

**Qué cubren esos libros.** El Libro Segundo regula el impuesto sobre la renta y complementarios (sujetos, base, tarifas, deducciones); el Libro Quinto, el procedimiento tributario (declaraciones, sanciones, cobro).

**Consecuencia.** Una retención nueva no queda en el vacío: hereda las reglas generales de sujeto, base, oportunidad y procedimiento.

**Ejemplo.** Una retención creada por decreto sobre un concepto nuevo, sin artículo propio en el Estatuto: se le aplican las reglas de sujeto, base, oportunidad y procedimiento de esos libros.

**Ojo con "en lo pertinente".** Es una cláusula de adaptación, no una remisión literal: no se aplican todas las reglas, sino las que resulten pertinentes al caso.

**Utilidad práctica.** Cuando encuentre una retención creada por decreto sin detalle, busque primero en estos libros antes de concluir que no hay regla.""",
"ET-366-2", 2026)

add("¿Qué es un agente de retención?",
"""Es la persona o entidad que, por intervenir en una operación, **debe practicar la retención por mandato legal**.

El art. 368 del ET: son agentes de retención o de percepción las **entidades de derecho público**, los **fondos de inversión**, los **fondos de valores**, los **fondos de pensiones de jubilación e invalidez**, los **consorcios**, las **comunidades organizadas**, las **uniones temporales** y las **demás personas naturales o jurídicas, sucesiones ilíquidas y sociedades de hecho**, que **por sus funciones intervengan en actos u operaciones** en los cuales deban, **por expresa disposición legal**, efectuar la retención o percepción del tributo.

**Dos elementos, no uno:**
1. intervenir en la operación;
2. que exista **disposición legal expresa** que obligue a retener.

**Parágrafo 1:** la competencia para autorizar o designar **autorretenedores**, y para suspender la autorización cuando no se garantice el pago, radica en el **Director de Impuestos y Aduanas Nacionales**.""",
"ET-368", 2026)

add("¿Los fondos de inversión retienen en la fuente?",
"""**Sí.** El art. 368-1 del ET regula la retención sobre la distribución de ingresos de los fondos del art. 23-1.

Los **fondos**, o las **sociedades que los administren**, o las **entidades financieras que realicen pagos a los inversionistas** —según lo establezca el Gobierno nacional— deben **efectuar la retención en la fuente que corresponda a los ingresos que distribuyan** entre los suscriptores o partícipes, **al momento del pago**.

**La salvedad:** excepto en los casos en los que **no se admita el diferimiento del ingreso**, en los términos que el artículo indica.

**Qué implica.** La retención no la hace el inversionista ni se difiere a su declaración: se practica en la distribución, en cabeza de quien paga.

**Relación con el art. 368.** Ese artículo incluye a los **fondos de inversión, fondos de valores y fondos de pensiones** dentro de la lista de agentes de retención. El art. 368-1 precisa cómo opera esa retención en la distribución de rendimientos.""",
"ET-368-1", 2026, art="ET arts. 23-1, 368 y 368-1")

add("No practiqué una retención de renta. ¿Qué pasa?",
"""**Usted responde por la suma que estaba obligado a retener.**

El art. 370 del ET: no realizada la retención o percepción, el agente **responderá por la suma que está obligado a retener o percibir**, sin perjuicio de su **derecho de reembolso** contra el contribuyente cuando satisfaga la obligación.

Y agrega: las **sanciones o multas** impuestas al agente por incumplir sus deberes son de su **exclusiva responsabilidad**.

**Ejemplo.** Pago de $10.000.000 con retención del 10% no practicada:

1. Retención debida: $1.000.000
2. El agente responde ante la DIAN por **$1.000.000**
3. Puede repetir contra el beneficiario, pero la sanción corre por su cuenta

**Diferencia con el art. 372.** Ese regula el caso contrario: cuando la retención **sí se efectuó**, el agente es el único responsable ante el fisco por el importe retenido, salvo los casos de vinculación económica que el artículo enumera.""",
"ET-370", 2026, art="ET arts. 370 y 372", computos=[pct(10000000, 10)])

add("Si mi empleado de nómina no retiene, ¿quién paga la sanción?",
"""**Hay responsabilidad solidaria** entre la persona natural que hace la retención y la jurídica que es el retenedor.

El art. 371 del ET establece, para el pago de las **sanciones pecuniarias**, responsabilidad solidaria:

a) entre la **persona natural encargada de hacer las retenciones** y la **persona jurídica** que tenga legalmente el carácter de retenedor;
b) entre la persona natural encargada y el **dueño de la empresa** si esta carece de personería jurídica;
c) en los demás casos que el artículo enumera.

**Cómo se lee.** El retenedor legal es la empresa; quien ejecuta materialmente la retención es el empleado. La sanción puede cobrarse a cualquiera de los dos.

**Diferencia con el art. 370.** El art. 370 se refiere a la **suma que debió retenerse** (la obligación tributaria); el art. 371, a las **sanciones**. Son dos frentes distintos y pueden coexistir.

**Recomendación.** Tener por escrito quién calcula y quién autoriza las retenciones reduce el riesgo, aunque no elimina la solidaridad legal.""",
"ET-371", 2026, art="ET arts. 370 y 371")

add("Si ya efectué la retención, ¿puede la DIAN cobrarle al proveedor?",
"""**No: usted es el único responsable ante el fisco por lo retenido**, salvo los casos de solidaridad.

El art. 372 del ET: efectuada la retención o percepción, **el agente es el único responsable ante el Fisco por el importe retenido o percibido**, salvo los casos en que hay **responsabilidad solidaria**, entre ellos:

a) cuando existe **vinculación económica** entre retenedor y contribuyente. Para este efecto, hay tal vinculación entre las **sociedades de responsabilidad limitada y asimiladas y sus socios o copartícipes**, y en los demás casos cuando se configure la vinculación en los términos del artículo.

**Qué implica.** Una vez retenido, el riesgo se traslada al agente: si no consigna, responde él, aunque el contribuyente ya haya sufrido el descuento.

**Ejemplo.** Retención de $500.000 practicada y no consignada: la DIAN cobra al agente los $500.000 más intereses (art. 377), sin perjuicio de la solidaridad si hay vinculación económica.

**Conexión:** el art. 376 obliga a consignar en los lugares y plazos que señale el Gobierno.""",
"ET-372", 2026, art="ET arts. 372, 376 y 377", computos=[500000])

add("¿Cómo imputo en mi declaración de renta lo que me retuvieron?",
"""Se **deduce del total del impuesto** en la liquidación privada.

El art. 373 del ET: en las respectivas **liquidaciones privadas** los contribuyentes **deducirán del total del impuesto sobre la renta y complementarios el valor del impuesto que les haya sido retenido**. La diferencia que resulte se paga en la proporción y dentro de los términos ordinarios de la liquidación privada.

**Ejemplo.**
1. Impuesto de renta determinado: $12.000.000
2. Retenciones que le practicaron en el año: $4.500.000
3. Saldo a pagar: $12.000.000 − $4.500.000 = **$7.500.000**

**Si las retenciones superan el impuesto**, resulta un **saldo a favor**, que se maneja según las reglas de compensación o devolución.

**Soporte.** Las retenciones se acreditan con los certificados que expide el retenedor (arts. 378 y 381). Sin certificado, la imputación se dificulta.

**Relación con el art. 374:** en la liquidación oficial, el impuesto retenido se acredita con base en el certificado expedido por el retenedor.""",
"ET-373", 2026, art="ET arts. 373, 374 y 379", computos=[12000000 - 4500000])

add("¿Cómo se acredita la retención en una liquidación oficial?",
"""Con el **certificado expedido por el retenedor**.

El art. 374 del ET: el impuesto retenido será **acreditado a cada contribuyente en la liquidación oficial** del impuesto sobre la renta y complementarios del correspondiente año gravable, **con base en el certificado que le haya expedido el retenedor**.

**Diferencia con el art. 373.** En la liquidación **privada** el contribuyente deduce lo retenido; en la **oficial**, la DIAN lo acredita, pero exige el certificado como soporte.

**Consecuencia práctica.** Si no tiene el certificado, la retención puede no reconocerse en la discusión oficial, aunque la haya sufrido.

**Qué debe contener el certificado** (art. 379): formulario diligenciado, año gravable y ciudad, datos del asalariado (apellidos, nombres, cédula o NIT), datos del agente retenedor (razón social, NIT, dirección) y el valor de los pagos o abonos efectuados, entre otros.

**Recomendación.** Reclamar el certificado a tiempo es parte del cumplimiento, no un trámite opcional.""",
"ET-374", 2026, art="ET arts. 373, 374 y 379")

add("¿Quién está obligado a efectuar la retención?",
"""Los **agentes de retención que, por sus funciones, intervengan en actos u operaciones** en los cuales deban efectuarla **por expresa disposición legal**.

El art. 375 del ET lo formula así: están obligados a efectuar la retención o percepción del tributo los agentes de retención que por sus funciones intervengan en actos u operaciones en los cuales deben, por expresa disposición legal, efectuar dicha retención o percepción.

**Los dos requisitos, otra vez:**
1. **intervención** en la operación;
2. **mandato legal expreso**.

**Qué no basta.** No basta con ser una empresa grande ni con tener una política interna de retención: hace falta la calidad de agente en los términos del art. 368 y la norma que asigne el concepto.

**Ejemplo.** Una persona natural comerciante con ingresos o patrimonio superiores a **30.000 UVT** en el año anterior debe retener sobre los pagos de los arts. 392, 395 y 401 (art. 368-2). Por debajo de ese umbral, no.

**Conexión:** el art. 376 impone consignar; el art. 377, los intereses por consignar tarde.""",
"ET-375", 2026, art="ET arts. 368, 368-2 y 375")

add("¿Dónde y cuándo consigno lo retenido?",
"""En los **lugares y dentro de los plazos que señale el Gobierno Nacional**.

El art. 376 del ET: las personas o entidades obligadas a hacer la retención **deberán consignar el valor retenido en los lugares y dentro de los plazos que para tal efecto señale el Gobierno Nacional**.

**Fíjese en lo que el artículo no dice:** no fija fechas ni bancos. Remite a la reglamentación. Por eso los vencimientos concretos hay que buscarlos en el decreto vigente y en el calendario tributario del año.

**Consecuencia de no consignar a tiempo.** El art. 377: la no consignación dentro de los plazos **causa intereses de mora**, liquidados y pagados **por cada mes o fracción de mes calendario de retardo**, conforme al art. 634.

**Ejemplo.** Retención de $2.000.000 consignada con dos meses y medio de retardo: se liquidan intereses por **tres** meses o fracciones, no por dos y medio.

**Y recuerde** el art. 372: efectuada la retención, el agente es el único responsable ante el fisco por ese importe.""",
"ET-376", 2026, art="ET arts. 376, 377 y 634", computos=[2000000])

add("Consigné la retención tarde. ¿Qué me cobran?",
"""**Intereses de mora**, por cada mes o fracción de mes calendario de retardo.

El art. 377 del ET: la no consignación de la retención en la fuente dentro de los plazos que indique el Gobierno **causará intereses de mora**, que se liquidan y pagan **por cada mes o fracción de mes calendario de retardo**, de acuerdo con lo previsto en el **art. 634**.

**La clave está en "o fracción".** Un retardo de un día en un mes nuevo cuenta como un mes completo para efectos de la liquidación.

**Ejemplo.** Retención de $1.500.000 consignada 40 días después del vencimiento:

1. Retardo: 1 mes y 10 días
2. Meses o fracciones: **2**
3. Los intereses se liquidan por 2 meses, con la tasa del art. 634

**Advertencia.** Los intereses no reemplazan la obligación: se paga la retención **más** los intereses, y pueden sumarse sanciones por no declarar o declarar tarde.

**Relación:** el art. 382 obliga a presentar declaración mensual de las retenciones que debieron efectuarse.""",
"ET-377", 2026, art="ET arts. 377, 382 y 634", computos=[1500000])

add("¿Debo expedir certificado de ingresos y retenciones a mis empleados?",
"""**Sí, anualmente.**

El art. 378 del ET: los agentes de retención deberán expedir **anualmente a los asalariados** un **Certificado de Ingresos y Retenciones** correspondiente al **año gravable inmediatamente anterior**, según el formato que prescriba la Dirección General de Impuestos Nacionales.

**Alcance.** Es para **asalariados**, es decir, pagos originados en una relación laboral o legal y reglamentaria.

**Por qué importa.** El art. 594 del ET: para los **asalariados no declarantes**, el certificado de ingresos y retenciones, con el cumplimiento de los requisitos legales, **reemplaza para todos los efectos la declaración** del impuesto sobre la renta.

**Y el art. 374:** en la liquidación oficial, el impuesto retenido se acredita con base en ese certificado.

**Consecuencia.** El certificado no es un documento interno: es el soporte del empleado frente a la DIAN y, para muchos, su única declaración.""",
"ET-378", 2026, art="ET arts. 374, 378 y 594")

add("Un empleado entró y salió en el mismo año. ¿Debo expedirle algún certificado?",
"""**Sí, uno de iniciación o terminación.**

El art. 378-1 del ET: toda persona jurídica o entidad **empleadora o contratante de servicios personales** deberá expedir un **certificado de iniciación o terminación** de cada una de las relaciones laborales o legales y reglamentarias, y/o de prestación de servicios, **que se inicien o terminen en el respectivo período gravable**.

Y el certificado expedido en la fecha de iniciación o terminación **debe entregarse al empleado** o a la persona indicada, en los términos del artículo.

**Diferencia con el art. 378.** El art. 378 es el certificado **anual** de ingresos y retenciones, para quien tuvo la relación durante el año. El art. 378-1 cubre los eventos de **inicio o fin** de la relación, aunque no coincidan con el cierre del año.

**Ejemplo.** Empleado vinculado del 1 de febrero al 30 de junio de 2026: además del certificado anual que corresponda, la empresa debe expedir el de iniciación y el de terminación.

**Ojo:** aplica también a **contratantes de servicios personales**, no solo a empleadores.""",
"ET-378-1", 2026, art="ET arts. 378 y 378-1")

add("¿Qué datos debe llevar el certificado de ingresos y retenciones?",
"""El art. 379 del ET enumera su contenido:

a) el **formulario** debidamente diligenciado;
b) **año gravable** y **ciudad** donde se consignó la retención;
c) **apellidos y nombres** del asalariado;
d) **cédula o NIT** del asalariado;
e) **apellidos y nombre o razón social** del agente retenedor;
f) **cédula o NIT** del agente retenedor;
g) **dirección** del agente retenedor;
h) el **valor de los pagos o abonos** efectuados a favor o por cuenta del asalariado, y los demás datos que el artículo detalla.

**Por qué importa el detalle.** El certificado es el soporte de la imputación de retenciones (art. 373) y, para el asalariado no declarante, **reemplaza la declaración** (art. 594). Un certificado incompleto debilita ambas cosas.

**Relación con el art. 380.** En el mismo formato, los **asalariados no declarantes** suministran datos adicionales —como otros ingresos y retenciones— y **garantizan con su firma** que la información es verdadera.

**Recomendación.** Cuadrar el certificado con la declaración de retenciones (art. 382) antes de entregarlo.""",
"ET-379", 2026, art="ET arts. 379, 380, 382 y 594")

add("¿Qué datos debo pedirle al asalariado no declarante?",
"""El art. 380 del ET: dentro del mismo formato del certificado de ingresos y retenciones, los **asalariados no declarantes** suministran, entre otros:

a) el **monto de otros ingresos** recibidos en el año gravable, provenientes de fuentes distintas a la relación laboral o legal y reglamentaria, **y la cuantía de la retención** practicada por esos conceptos;
b) los demás datos que el artículo enumera.

Y deben **garantizar con su firma** que la información consignada es verdadera.

**Por qué existe.** El empleador solo conoce lo que paga él. Si el trabajador tiene otros ingresos, el certificado quedaría incompleto y el cálculo de la retención, distorsionado.

**Consecuencia.** La firma traslada al trabajador la responsabilidad por la veracidad de esos datos adicionales, sin perjuicio de las obligaciones del retenedor.

**Relación:** el art. 594 hace que el certificado **reemplace la declaración** del asalariado no declarante. Por eso lo que se declare allí importa tanto.""",
"ET-380", 2026, art="ET arts. 379, 380 y 594")

add("Retuve a un proveedor que no es empleado. ¿Qué certificado le doy?",
"""Un **certificado de retenciones por otros conceptos**.

El art. 381 del ET: cuando se trate de conceptos de retención **diferentes** de los originados en la relación laboral o legal y reglamentaria, los agentes retenedores deberán expedir **anualmente** un certificado de retenciones que contendrá, entre otros:

a) **año gravable** y **ciudad** donde se consignó la retención;
b) **apellidos y nombre o razón social y NIT** del retenedor;
c) **dirección** del agente retenedor;
d) **apellidos y nombre o razón social y NIT** de la persona o entidad a quien se le practicó la retención;
e) los demás datos que el artículo detalla.

**Diferencia con el art. 378.** El art. 378 es para **asalariados**; el art. 381, para honorarios, servicios, arrendamientos, comisiones y demás conceptos distintos de la relación laboral.

**Por qué importa.** Ese certificado es el soporte con el que el proveedor imputa la retención en su declaración (art. 373) y la acredita en una liquidación oficial (art. 374).

**Buena práctica:** entregarlo aunque no lo pidan, para evitar que el proveedor quede sin soporte.""",
"ET-381", 2026, art="ET arts. 373, 374, 378 y 381")

add("¿Los agentes de retención deben presentar declaración mensual?",
"""**Sí.** El art. 382 del ET: los agentes de retención en la fuente deberán presentar **declaración mensual de las retenciones que debieron efectuar** durante el respectivo mes, de conformidad con lo establecido en los **arts. 604 a 606**.

**Detalle importante:** la declaración es de las retenciones que **debieron efectuar**, no solo de las que efectivamente practicaron. Eso conecta con el art. 370: si no retuvo, igual responde.

**Qué implica.** La declaración mensual es una obligación autónoma, distinta de la declaración de renta del agente.

**Ejemplo.** Agente que en marzo debía retener $2.000.000 y no retuvo: debe declarar y responder por esas retenciones, además de asumir las sanciones del caso.

**Relación con la consignación.** El art. 376 fija el deber de consignar; el art. 382, el de declarar. Son dos obligaciones que se cumplen por separado, aunque el formulario suela integrarlas.""",
"ET-382", 2026, art="ET arts. 370, 376 y 382", computos=[2000000])

add("¿Qué es el procedimiento 1 de retención sobre salarios?",
"""Es uno de los dos sistemas que el retenedor puede aplicar, y consiste en **buscar el valor a retener en la tabla según el pago del mes**.

El art. 385 del ET: con relación a los pagos gravables **diferentes de la cesantía, los intereses sobre cesantía y la prima mínima legal de servicios del sector privado o de navidad del sector público**, el "valor a retener" mensualmente es el indicado frente al **intervalo de la tabla** al cual correspondan **la totalidad de los pagos** que se hagan al trabajador, directa o indirectamente, durante el mes.

**Pagos por períodos inferiores a 30 días.** El artículo permite calcular así:
a) el total de los pagos gravables del período se **divide por el número de días** y se **multiplica por 30**;
b) se determina el **porcentaje de retención** de la tabla frente al valor obtenido, y ese porcentaje se aplica a la **totalidad de los pagos gravables** del período.

**Ojo:** la tabla del art. 383 es una imagen en la fuente consultada, así que aquí se explica el procedimiento, no los rangos.""",
"ET-385", 2026, art="ET arts. 383 y 385")

add("¿Cómo funciona el cálculo semestral de retención con porcentaje fijo?",
"""Es el sistema de **porcentaje fijo semestral**.

El art. 386 del ET: para los pagos gravables distintos de la cesantía y sus intereses, el valor a retener mensualmente resulta de aplicar a la totalidad de esos pagos del mes **el porcentaje fijo de retención semestral** que corresponda al trabajador.

**Cómo se calcula ese porcentaje:**
1. se calcula en **junio y diciembre** de cada año;
2. se aplica a los ingresos de los **seis meses siguientes** al del cálculo;
3. el porcentaje es el que figure en la tabla frente al intervalo que corresponda a **dividir por 13 la sumatoria de todos los pagos gravables de los 12 meses anteriores**, sin incluir cesantía ni sus intereses.

**Ejemplo numérico del paso 3.** Pagos gravables de los últimos 12 meses: $156.000.000.

1. Sumatoria: $156.000.000
2. Dividida por 13: $12.000.000
3. Ese valor se ubica en la tabla del art. 383 y de allí sale el porcentaje fijo

**Ventaja.** Da estabilidad al empleado durante el semestre, a diferencia del procedimiento 1, que se recalcula cada mes.""",
"ET-386", 2026, art="ET arts. 383 y 386", computos=[156000000 // 13])

add("¿Qué puedo restar de la base de retención de un empleado?",
"""El art. 387 del ET enumera las **deducciones que se restarán de la base de retención**, entre ellas:

- los **intereses y la corrección monetaria** de préstamos para adquisición de vivienda, con los límites del artículo;
- los **pagos a salud y pensiones** obligatorios, en los términos que el artículo señala;
- los **aportes a cuentas de ahorro para el fomento de la construcción (AFC)** y a fondos de pensiones voluntarias, con sus límites;
- los **pagos por dependientes** económicos, en las condiciones del artículo;
- y los demás que el artículo detalla.

**Importante:** este artículo **no fija los topes en pesos ni en UVT de forma aislada**; remite a límites que en varios casos se expresan en UVT o en porcentajes. Por eso, para aplicarlo, hay que leer cada numeral completo.

**Relación con el art. 388.** Ese artículo es el que ordena la **depuración de la base**: primero se restan los ingresos no constitutivos de renta, luego las deducciones del art. 387 y las rentas exentas, con el límite del **40%**.

**Ojo:** la tabla del art. 383, que traduce la base a retención, es una imagen en la fuente consultada.""",
"ET-387", 2026, art="ET arts. 383, 387 y 388")

add("La empresa paga la alimentación de mi empleado. ¿Eso es ingreso para él?",
"""**Depende del monto y del salario.**

El art. 387-1 del ET: los pagos que efectúen los patronos a favor de **terceras personas** por concepto de **alimentación del trabajador o su familia**, o por suministro de alimentación en restaurantes propios o de terceros, y los pagos por **vales o tiquetes** para adquirir alimentos, son:

- **deducibles** para el empleador;
- **no constituyen ingreso** para el trabajador, sino para el **tercero** que suministra los alimentos o presta el servicio de restaurante, sometido a la retención que le corresponda;

**siempre que el salario del trabajador beneficiado no exceda de 310 UVT**.

**El límite del exceso.** Cuando los pagos en el mes en beneficio del trabajador o su familia **excedan 41 UVT**, el exceso **sí constituye ingreso tributario del trabajador**, sometido a retención por ingresos laborales.

**Dos condiciones, entonces:** salario del beneficiado ≤ 310 UVT, y pago mensual ≤ 41 UVT para que no haya ingreso.

**Excepción:** lo dispuesto no aplica a los **gastos de representación** de las empresas, que son deducibles para estas.""",
"ET-387-1", 2026)

add("¿Cómo se depura la base de retención de un pago laboral?",
"""El art. 388 del ET fija los factores que se pueden **detraer** de la base:

1. los **ingresos no constitutivos de renta ni ganancia ocasional** que la ley prevé de manera taxativa;
2. las **deducciones del art. 387** y las **rentas exentas** que la ley prevé de manera taxativa.

**El límite clave:** la suma total de deducciones y rentas exentas **no podrá superar el 40%** del resultado de restar del pago o abono en cuenta los ingresos no constitutivos de renta imputables.

**La excepción:** esa limitación **no aplica** al pago de **pensiones** de jubilación, invalidez, vejez, sobrevivientes y riesgos profesionales, a las **indemnizaciones sustitutivas** de las pensiones ni a las **devoluciones de ahorro pensional**.

**Ejemplo.** Pago laboral de $10.000.000 sin ingresos no constitutivos:

1. Base antes del límite: $10.000.000
2. Tope de deducciones y rentas exentas: 40% = $4.000.000
3. Si sus deducciones suman $5.000.000, solo puede restar $4.000.000

**Además**, el artículo permite aplicar la exención del numeral 10 del art. 206 a honorarios y compensación por servicios personales en los casos que indica.""",
"ET-388", 2026, art="ET arts. 206, 387 y 388", computos=[pct(10000000, 40)])

add("Me pagan por una billetera digital. ¿Me retienen en la fuente?",
"""**No, si usted es persona natural no responsable de IVA y son actividades ordinarias.**

El art. 401-4 del ET: los pagos o abonos en cuenta susceptibles de constituir ingreso tributario a favor de **personas naturales no responsables de IVA** por **actividades ordinarias** provenientes de transferencias a través de **proveedores de servicios de pago, agregadores, entidades adquirentes o pagadoras**, **no están sujetos a retención en la fuente por impuesto de renta**.

**Tres condiciones:**
1. beneficiario persona natural **no responsable de IVA**;
2. ingresos por **actividades ordinarias**;
3. pago a través de esos intermediarios de pago.

**Ejemplo.** Un domiciliario que recibe $2.000.000 mensuales por una plataforma de pagos, sin ser responsable de IVA: no hay retención por renta sobre esos pagos.

**Ojo con el alcance.** La exclusión es de **renta**. No dice nada sobre otros impuestos ni sobre la obligación de declarar si se superan los topes del art. 592.

**Y cuidado:** si el beneficiario **sí** es responsable de IVA, la regla no aplica.""",
"ET-401-4", 2026, art="ET arts. 401-4 y 592", computos=[2000000])

add("Pagué a un proveedor extranjero que no tiene renta de fuente nacional. ¿Retengo?",
"""**No.** El art. 418 del ET: **no habrá retención** sobre los pagos o abonos en cuenta que **no correspondan a rentas o ganancias ocasionales de fuente nacional**, hecho que **deberá demostrarse** cuando la Dirección General de Impuestos Nacionales lo exija.

**La carga de la prueba es suya.** No basta con afirmar que el pago no es de fuente nacional: hay que poder demostrarlo.

**Cómo se relaciona con el art. 406.** Ese artículo obliga a retener a quienes paguen rentas **sujetas a impuesto en Colombia** a favor de sociedades o entidades extranjeras sin domicilio, personas naturales extranjeras sin residencia y sucesiones ilíquidas de extranjeros no residentes. Si la renta no es de fuente nacional, no hay sujeción y, por tanto, no hay retención.

**Ejemplo.** Pago a una empresa extranjera por un servicio que se presta y se aprovecha íntegramente fuera del país, sin vinculación con rentas de fuente nacional: no se retiene, pero debe conservar la prueba.

**Consejo:** documente el análisis antes de pagar, no después del requerimiento.""",
"ET-418", 2026, art="ET arts. 406 y 418")

add("¿Qué debo conservar si hago pagos al exterior?",
"""El **comprobante de consignación de lo retenido** y el cumplimiento del **régimen cambiario**.

El art. 419 del ET: sin perjuicio de los requisitos para la aceptación de gastos en el exterior que tengan relación de causalidad con rentas de fuente dentro del país, el contribuyente debe:

1. **conservar el comprobante de consignación de lo retenido** a título de impuesto sobre la renta, **si lo pagado constituye para su beneficiario ingreso gravable en Colombia**;
2. **cumplir las regulaciones del régimen cambiario vigente**.

**Por qué importa.** Sin ese comprobante, el gasto puede cuestionarse en renta, aunque la operación sea real.

**Ejemplo.** Consultoría pagada a una sociedad extranjera con retención del 20% (art. 408): debe conservar el comprobante de consignación de esa retención para soportar la deducción.

**Si el pago no es ingreso gravable en Colombia**, la exigencia del comprobante no aplica, pero siguen las reglas cambiarias.

**Conexión:** el art. 418 (no retención cuando no hay renta de fuente nacional) y el art. 408 (tarifas).""",
"ET-419", 2026, art="ET arts. 408, 418 y 419")

add("La Nación paga intereses de deuda externa. ¿Hay retención?",
"""**No.** El art. 416 del ET: el pago por la **Nación y demás entidades de derecho público** del **principal, intereses, comisiones y demás gastos** correspondientes a **empréstitos y títulos de deuda externa** **no está sujeto a retención en la fuente**.

**Qué cubre.** No solo los intereses: también el principal, las comisiones y los demás gastos asociados a esos empréstitos y títulos.

**Quién queda cubierto.** La Nación y las demás entidades de derecho público. No es una exención general para cualquier pagador.

**Contraste con el art. 408.** Ese artículo sí grava con retención los rendimientos financieros pagados a no residentes en créditos de un año o más (15%) y otras operaciones. La diferencia es el sujeto pagador y el tipo de operación: aquí se trata de deuda externa de entidades públicas.

**Ejemplo.** Si una empresa privada paga intereses a un acreedor del exterior, aplica el art. 408; si paga la Nación por su deuda externa, aplica la exclusión del art. 416.""",
"ET-416", 2026, art="ET arts. 408 y 416")

add("¿Puedo aplicar una tarifa de retención distinta a la que me corresponde?",
"""**Sí, pero solo hacia arriba.** El art. 383 del ET, parágrafo 3: las personas naturales podrán **solicitar la aplicación de una tarifa de retención superior** a la determinada conforme a ese artículo, para lo cual deberán **indicarla por escrito al respectivo pagador**.

Y el incremento aplica **a partir del mes siguiente a la presentación de la solicitud**.

**Por qué alguien lo haría.** Para evitar un saldo a pagar alto en la declaración de renta: retener más durante el año equivale a pagar a cuenta.

**Lo que no se puede.** Solicitar una tarifa **menor**: el artículo solo habilita el aumento.

**Ejemplo.** Trabajador cuya tarifa de retención sería del 8% y pide por escrito el 12%: desde el mes siguiente el pagador debe retenerle el 12%.

**Forma.** La solicitud debe ser **escrita**; una instrucción verbal no cumple el requisito.

**Conexión:** el parágrafo 2 del art. 383 regula la retención sobre rentas de trabajo que no provienen de relación laboral, con pagos "mensualizados".""",
"ET-383", 2026)

add("¿Cómo se retiene a un pensionado?",
"""Con la tabla del art. 383, pero **sin retención sobre la parte exenta**.

El art. 383 del ET incluye expresamente entre los pagos sujetos a su tabla los **pagos recibidos por concepto de pensiones** de jubilación, invalidez, vejez, de sobrevivientes y sobre riesgos laborales.

**Y el parágrafo 4 pone el límite:** la retención de ese artículo **no será aplicable** a los pagos por concepto de pensiones **que correspondan a rentas exentas, en los términos del art. 206**.

**Qué implica.** Primero se identifica la parte exenta de la pensión según el art. 206 (numeral 5) y solo sobre lo que exceda se aplica la tabla.

**Ejemplo.** Pensión mensual de $8.000.000: si una parte está exenta por el art. 206, la base de retención es el exceso, no el total.

**Ojo:** el art. 337 del ET regula la cédula de pensiones y remite a los límites del art. 206 para la renta líquida cedular. Son normas conectadas: la retención y la declaración deben partir de la misma delimitación de lo exento.""",
"ET-383", 2026, art="ET arts. 206, 337 y 383")

add("¿Qué pasa con la retención si el pago es por un contrato de varios meses?",
"""Se hace por **pagos mensualizados**.

El parágrafo 2 del art. 383 del ET: la retención de ese artículo aplica también a los pagos por **rentas de trabajo que no provengan de una relación laboral o legal y reglamentaria**, y se hace por "pagos mensualizados".

**El procedimiento:**
1. se toma el **monto total del contrato**;
2. se le restan los **aportes obligatorios a salud y pensiones**;
3. se **divide por el número de meses de vigencia** del contrato;
4. ese valor mensual es la **base de retención** que se ubica en la tabla.

**Si los pagos no son mensuales**, el pagador debe hacer el cálculo igual y, **cuando realice el pago, retener el equivalente a la suma total de la retención mensualizada**.

**Ejemplo.** Contrato de $24.000.000 a 12 meses, sin aportes:

1. Base mensual: $24.000.000 ÷ 12 = $2.000.000
2. Esa base se ubica en la tabla del art. 383
3. Si el pago se hace en un solo desembolso, se retiene la suma de las 12 retenciones mensuales

**Consecuencia.** No se puede fraccionar el contrato para reducir la base mensual.""",
"ET-383", 2026, art="ET arts. 383 y 386", computos=[24000000 // 12])
