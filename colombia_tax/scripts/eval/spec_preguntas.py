# -*- coding: utf-8 -*-
"""Preguntas de evaluacion AUTORADAS a mano (datos). Los fragmentos NO estan aqui:
build_eval.py los extrae del corpus por offsets a partir de la clave `key`.

Formato de cada tupla de impuestos:
  (tipo, fuente_id, key, pregunta, respuesta | [correcta, d1, d2, d3], respuesta_normalizada, anio_cifra, nota_anio)
 - tipo 'cifra': respuesta = texto literal en el fragmento.
 - tipo 'opcion_multiple': lista [correcta, d1, d2, d3]; la correcta debe aparecer literal en el fragmento.
 - tipo 'articulo': respuesta = numero de articulo (igual al campo `articulo` del registro).
Para anio_cifra se usa None / 2026 (texto vigente consultado el 2026-12-02) o el anio indicado.
"""

V = 2026
NV = "texto vigente consultado el 2026-12-02"

# --------------------------------------------------------------------------- IVA (35)
IVA = [
    # cifra (18)
    ("cifra", "ET-468", "La tarifa general del impuesto sobre las ventas es del diecinueve",
     "¿Cuál es la tarifa general del impuesto sobre las ventas (IVA) en Colombia?", "19%", "19", V, NV),
    ("cifra", "ET-468-1", "están gravados con la tarifa del cinco",
     "¿Con qué tarifa del IVA están gravados los bienes relacionados en el artículo 468-1 del Estatuto Tributario?", "5%", "5", V, NV),
    ("cifra", "ET-437", "inferiores a 3.500 UVT",
     "Para no ser responsable del IVA, entre otros requisitos (parágrafo 3 del artículo 437), la persona natural debe haber obtenido, en el año anterior o en el año en curso, ingresos brutos totales provenientes de la actividad inferiores a cuántas UVT?", "3.500 UVT", "3500", V, NV),
    ("cifra", "ET-437", "Los límites de que trata el parágrafo 3 de este artículo serán 4.000 UVT",
     "Los límites del parágrafo 3 del artículo 437 (condiciones para no ser responsable del IVA) pasan a ser de cuántas UVT para los prestadores de servicios personas naturales que derivan sus ingresos de contratos con el Estado?", "4.000 UVT", "4000", V, NV),
    ("cifra", "ET-437-1", "La retención podrá ser hasta del cincuenta por ciento",
     "¿Hasta qué porcentaje del valor del impuesto puede llegar la retención en la fuente en el impuesto sobre las ventas, de acuerdo con lo que determine el Gobierno nacional?", "50%", "50", V, NV),
    ("cifra", "ET-437-1", "será aplicable la tarifa del quince por ciento",
     "En los pagos sujetos a retención de IVA en los que no exista una retención en la fuente especial establecida mediante decreto reglamentario, ¿qué tarifa de retención es aplicable?", "15%", "15", V, NV),
    ("cifra", "ET-437-4", "será retenido en el 100% por la siderúrgica",
     "¿Qué porcentaje del IVA generado en la venta de chatarra a las siderúrgicas debe retener la siderúrgica?", "100%", "100", V, NV),
    ("cifra", "ET-457", "inferior al tres por ciento (3%)",
     "En la venta de activos fijos realizada habitualmente por cuenta y a nombre de terceros, ¿qué porcentaje mínimo del precio de venta debe alcanzar la base gravable del IVA, como regla general?", "3%", "3", V, NV),
    ("cifra", "ET-457-1", "setenta por ciento (70%) del valor de enajenación",
     "En la venta de salvamentos de vehículos automotores siniestrados por hurto e indemnizados por compañías de seguros generales, ¿qué porcentaje del valor de enajenación se presume como base gravable del IVA?", "70%", "70", V, NV),
    ("cifra", "ET-461", "cincuenta por ciento (50%) de su valor",
     "En el transporte internacional de pasajeros gravado con IVA, cuando el tiquete se expide de ida y regreso, ¿sobre qué porcentaje de su valor se liquida el impuesto?", "50%", "50", V, NV),
    ("cifra", "ET-449", "cuarenta por ciento (40%) o más",
     "Para efectos de la base gravable del IVA, existe vinculación económica por financiación cuando qué porcentaje o más de los ingresos operacionales de la entidad financiera proviene de la financiación de operaciones efectuadas por el responsable o sus vinculados?", "40%", "40", V, NV),
    ("cifra", "ET-463", "inferior al 40% del precio promedio nacional",
     "La base gravable del IVA de los licores de producción nacional no puede ser inferior a qué porcentaje del precio promedio nacional al detal fijado semestralmente por el DANE para la botella de aguardiente anisado de 750 c.c.?", "40%", "40", V, NV),
    ("cifra", "ET-476", "primeros trescientos veinticinco (325) minutos",
     "En el servicio telefónico local, ¿cuántos minutos mensuales facturados a los usuarios de los estratos 1, 2 y 3 están excluidos del IVA?", "325", "325", V, NV),
    ("cifra", "ET-476", "inferiores a 180.000 UVT",
     "Los servicios de publicidad en periódicos están excluidos del IVA cuando sus ventas en publicidad a 31 de diciembre del año inmediatamente anterior son inferiores a cuántas UVT?", "180.000 UVT", "180000", V, NV),
    ("cifra", "ET-424", "cuyo valor no exceda de cincuenta (50) UVT",
     "Según el artículo 424, ¿hasta qué valor en UVT están excluidos del IVA los computadores personales de escritorio o portátiles?", "50", "50", V, NV),
    ("cifra", "ET-424", "cuyo valor no exceda de veintidós (22) UVT",
     "Según el artículo 424, ¿hasta qué valor en UVT están excluidos del IVA los dispositivos móviles inteligentes (tabletas y celulares)?", "22", "22", V, NV),
    ("cifra", "ET-420", "doscientos noventa (290)",
     "En el IVA sobre juegos localizados (artículo 420), ¿a cuántas UVT equivale la base gravable mensual de las mesas de juegos?", "290", "290", V, NV),
    ("cifra", "ET-420", "tres (3) Unidades de Valor Tributario (UVT) por cada silla",
     "En el IVA sobre juegos localizados (artículo 420), ¿cuántas UVT por cada silla constituyen la base gravable mensual de los juegos de bingo?", "3", "3", V, NV),
    # opcion multiple (12)
    ("opcion_multiple", "ET-421-1", "Corresponderá a la compañía aérea",
     "En el caso de los tiquetes aéreos internacionales adquiridos en el exterior para ser utilizados originando el viaje en el territorio nacional, ¿a quién corresponde liquidar y efectuar el recaudo del IVA al momento de su utilización?",
     ["la compañía aérea", "la agencia de viajes que vendió el tiquete", "el pasajero, mediante declaración ante la DIAN", "el aeropuerto de origen del viaje"], None, None, None),
    ("opcion_multiple", "ET-429", "En las ventas, en la fecha de emisión de la factura",
     "Según el artículo 429 del Estatuto Tributario, ¿en qué momento se causa el IVA en las ventas cuando existe factura o documento equivalente?",
     ["en la fecha de emisión de la factura o documento equivalente", "en la fecha de presentación de la declaración del IVA", "en el momento del pago total por parte del comprador", "en la fecha de cierre contable del año"], None, None, None),
    ("opcion_multiple", "ET-432", "el gravamen se causa en el momento del pago",
     "En el servicio de teléfonos de que trata el artículo 476 numerales 10 y 11, ¿en qué momento se causa el gravamen del IVA?",
     ["en el momento del pago correspondiente hecho por el usuario", "en el momento de la instalación de la línea", "en la fecha de emisión de la factura del período", "al finalizar el año gravable"], None, None, None),
    ("opcion_multiple", "ET-438", "el responsable será el mandante",
     "En las ventas por cuenta y a nombre de terceros donde la totalidad del valor de la operación corresponde a quien encomendó la venta, como en el caso de la agencia comercial, ¿quién es el responsable del IVA?",
     ["el mandante", "el agente comercial", "el comprador del bien", "la DIAN"], None, None, None),
    ("opcion_multiple", "ET-454", "No forman parte de la base gravable los descuentos efectivos",
     "¿Cuál de los siguientes valores NO forma parte de la base gravable del IVA, según el artículo 454?",
     ["los descuentos efectivos que consten en la factura o documento equivalente", "los gastos de financiación ordinaria, extraordinaria o moratoria cobrados al adquirente", "los acarreos e instalaciones, aunque se facturen por separado", "los seguros y comisiones cobrados al adquirente como erogaciones complementarias"], None, None, None),
    ("opcion_multiple", "ET-458", "la base gravable será el valor comercial de los bienes",
     "En los retiros de bienes corporales muebles hechos por el responsable para su uso o para formar parte de los activos fijos de la empresa, ¿cuál es la base gravable del IVA?",
     ["el valor comercial de los bienes", "el costo de adquisición de los bienes", "el valor en libros de los bienes", "el precio de venta al por mayor"], None, None, None),
    ("opcion_multiple", "ET-483", "por la diferencia entre el impuesto generado",
     "Para los responsables del IVA, en el caso de venta y prestación de servicios, ¿cómo se determina el impuesto, según el artículo 483?",
     ["por la diferencia entre el impuesto generado por las operaciones gravadas, y los impuestos descontables legalmente autorizados", "por la suma del impuesto generado y los impuestos descontables del período", "por el valor total de los impuestos descontables del período", "por el valor del impuesto generado sin deducción alguna"], None, None, None),
    ("opcion_multiple", "ET-509", 'cuya denominación será',
     "¿Qué denominación debe tener la cuenta mayor o de balance que los responsables del IVA del régimen común deben llevar, según el artículo 509?",
     ["impuesto a las ventas por pagar", "impuesto a las ventas retenido", "saldo a favor del impuesto sobre las ventas", "impuesto descontable acumulado"], None, None, None),
    ("opcion_multiple", "ET-510", "deberán llevar una cuenta denominada",
     "¿Cómo se denomina la cuenta que deben llevar los agentes de retención del IVA para registrar la causación y pago de los valores retenidos?",
     ["impuesto a las ventas retenido", "impuesto a las ventas por pagar", "retención en la fuente por pagar", "impuesto descontable en compras"], None, None, None),
    ("opcion_multiple", "ET-479", "También se encuentran exentos del impuesto",
     "¿Qué tratamiento reciben en el IVA los bienes corporales muebles que se exportan?",
     ["se encuentran exentos del impuesto", "están excluidos del impuesto", "están gravados a la tarifa del 5%", "están gravados a la tarifa general"], None, None, None),
    ("opcion_multiple", "ET-492", "Los créditos y deudas incobrables",
     "¿Qué efecto tienen los créditos y deudas incobrables sobre los impuestos descontables del IVA?",
     ["en ningún caso darán derecho a descuento", "darán derecho a descuento en el período en que se castiguen", "darán derecho a descuento del cincuenta por ciento del impuesto", "darán derecho a devolución bimestral"], None, None, None),
    ("opcion_multiple", "ET-436", "el impuesto se pagará en pesos colombianos",
     "En los seguros de daños autorizados en moneda extranjera por el Superintendente Bancario, ¿en qué moneda y a qué tipo de cambio se paga el IVA?",
     ["se pagará en pesos colombianos al tipo de cambio vigente en la fecha de emisión de la póliza", "se pagará en pesos colombianos al tipo de cambio vigente en la fecha de presentación de la declaración", "se pagará en dólares al tipo de cambio del día del pago", "se pagará en la moneda extranjera en que se expidió la póliza"], None, None, None),
    # articulo (5)
    ("articulo", "ET-485", "Los impuestos descontables son",
     "¿Qué artículo del Estatuto Tributario enumera cuáles son los impuestos descontables del IVA (el IVA facturado al responsable por la adquisición de bienes corporales muebles y servicios, y el impuesto pagado en la importación de bienes corporales muebles)?", "485", "485", None, None),
    ("articulo", "ET-511", "deberán entregar factura o documento equivalente",
     "¿Qué artículo del Estatuto Tributario obliga a los responsables del IVA a entregar factura o documento equivalente por todas las operaciones que realicen?", "511", "511", None, None),
    ("articulo", "ET-437-1", "se establece la retención en la fuente en este impuesto",
     "¿Qué artículo del Estatuto Tributario establece la retención en la fuente en el impuesto sobre las ventas, que debe practicarse en el momento en que se realice el pago o abono en cuenta, lo que ocurra primero?", "437-1", "437-1", None, None),
    ("articulo", "ET-441", "Los clubes sociales o deportivos",
     "¿Qué artículo del Estatuto Tributario define a los clubes sociales o deportivos responsables del IVA como las personas jurídicas que tienen sede social para la reunión, recreo o práctica de deporte de sus asociados?", "441", "441", None, None),
    ("articulo", "ET-422", "adquieren su individualidad mediante procesos de montaje",
     "¿Qué artículo del Estatuto Tributario dispone que, para efectos del IVA, también se consideran bienes corporales muebles los bienes que adquieren su individualidad mediante procesos de montaje, instalación u otros similares y que se adhieran a inmuebles?", "422", "422", None, None),
]

# --------------------------------------------------------------------------- RETENCION (30)
RET = [
    # cifra (19)
    ("cifra", "ET-365", "máximo cuatro punto cinco",
     "¿Cuál es el porcentaje máximo de retención en la fuente por otros ingresos tributarios sobre el respectivo pago o abono en cuenta, según el artículo 365?", "4.5%", "4.5", V, NV),
    ("cifra", "ET-366", "no podrán exceder del tres por ciento",
     "Las nuevas retenciones en la fuente que establezca el Gobierno sobre pagos susceptibles de constituir ingreso tributario no podrán exceder de qué porcentaje del respectivo pago o abono en cuenta (artículo 366)?", "3%", "3", V, NV),
    ("cifra", "ET-368-2", "superiores a 30.000 UVT",
     "Las personas naturales comerciantes deben practicar retención en la fuente si en el año inmediatamente anterior tuvieron un patrimonio bruto o unos ingresos brutos superiores a cuántas UVT?", "30.000 UVT", "30000", V, NV),
    ("cifra", "ET-387-1", "no exceda de 310 UVT",
     "Los pagos del empleador por alimentación del trabajador o su familia son deducibles para el empleador y no constituyen ingreso para el trabajador siempre que el salario del trabajador beneficiado no exceda de cuántas UVT (artículo 387-1)?", "310 UVT", "310", V, NV),
    ("cifra", "ET-387-1", "excedan la suma de 41 UVT",
     "Cuando los pagos mensuales de alimentación en beneficio del trabajador o de su familia excedan de cuántas UVT, el exceso constituye ingreso tributario del trabajador sometido a retención en la fuente por ingresos laborales (artículo 387-1)?", "41 UVT", "41", V, NV),
    ("cifra", "ET-390", "En ningún caso la tarifa podrá sobrepasar",
     "La tarifa de retención en la fuente sobre dividendos y participaciones (artículo 49) la determina el Gobierno Nacional, pero en ningún caso puede sobrepasar qué porcentaje?", "35%", "35", V, NV),
    ("cifra", "ET-392", "sin que en ningún caso sobrepasen el 20%",
     "Respecto de honorarios, comisiones y arrendamientos, ¿qué porcentaje del respectivo pago no pueden sobrepasar los porcentajes de retención que determine el Gobierno mediante decreto?", "20%", "20", V, NV),
    ("cifra", "ET-392", "la tarifa no podrá sobrepasar el 15%",
     "Tratándose de servicios no profesionales, ¿qué porcentaje del respectivo pago o abono en cuenta no puede sobrepasar la tarifa de retención en la fuente?", "15%", "15", V, NV),
    ("cifra", "ET-392", "honorarios y comisiones, percibidos por los contribuyentes no obligados",
     "¿Cuál es la tarifa de retención en la fuente para honorarios y comisiones percibidos por contribuyentes no obligados a presentar declaración de renta y complementarios?", "10%", "10", V, NV),
    ("cifra", "ET-392", "para los servicios percibidos por los contribuyentes no obligados",
     "¿Cuál es la tarifa de retención en la fuente para los servicios percibidos por contribuyentes no obligados a presentar declaración de renta y complementarios?", "6%", "6", V, NV),
    ("cifra", "ET-398", "equivalente al uno por ciento",
     "Los ingresos que obtengan las personas naturales por la enajenación de activos fijos están sometidos a una retención en la fuente equivalente a qué porcentaje del valor de la enajenación?", "1%", "1", V, NV),
    ("cifra", "ET-401-1", "excedan de 5 UVT",
     "La retención en la fuente del 3% sobre los ingresos de los colocadores independientes de juegos de suerte y azar solo se aplica cuando sus ingresos diarios excedan de cuántas UVT?", "5 UVT", "5", V, NV),
    ("cifra", "ET-401-3", "cuatro (204)",
     "Las indemnizaciones derivadas de una relación laboral o legal y reglamentaria están sometidas a retención del 20% para trabajadores que devenguen ingresos superiores al equivalente a cuántas UVT?", "204", "204", V, NV),
    ("cifra", "ET-404-1", "sea superior a 48 UVT",
     "La retención en la fuente sobre pagos o abonos en cuenta por concepto de loterías, rifas, apuestas y similares se efectúa cuando el valor del pago sea superior a cuántas UVT?", "48 UVT", "48", V, NV),
    ("cifra", "ET-408", "prima cedida por reaseguros",
     "¿Qué tarifa de retención en la fuente a título de renta se aplica a los pagos por prima cedida por reaseguros realizados a personas no residentes o no domiciliadas en el país?", "1%", "1", V, NV),
    ("cifra", "ET-408", "administración o dirección de que trata el artículo 124",
     "¿Qué tarifa de retención en la fuente se aplica a los pagos por concepto de administración o dirección (artículo 124) realizados a personas no residentes o no domiciliadas en el país?", "33%", "33", V, NV),
    ("cifra", "ET-409", "únicamente se causará impuesto sobre la renta a la tarifa del siete",
     "A los profesores extranjeros sin residencia en el país contratados por períodos no superiores a cuatro meses por instituciones de educación superior aprobadas por el ICFES, ¿a qué tarifa se les causa el impuesto sobre la renta?", "7%", "7", V, NV),
    ("cifra", "ET-414-1", "a la tarifa del cinco por ciento",
     "¿Qué tarifa de retención en la fuente se aplica a los pagos por servicios de transporte internacional prestados por empresas de transporte aéreo o marítimo sin domicilio en el país?", "5%", "5", V, NV),
    ("cifra", "ET-415", "la tarifa será del quince por ciento",
     "En los pagos al exterior por conceptos no contemplados en los artículos anteriores y diferentes a ganancias ocasionales, ¿qué tarifa de retención se aplica sobre el valor bruto del pago o abono en cuenta?", "15%", "15", V, NV),
    # opcion multiple (8)
    ("opcion_multiple", "ET-369", "a) Los no contribuyentes no declarantes",
     "Según el artículo 369 del Estatuto Tributario, ¿a cuál de los siguientes receptores de pagos NO se les practica retención en la fuente?",
     ["los no contribuyentes no declarantes, a que se refiere el artículo 22", "las sociedades anónimas contribuyentes declarantes del impuesto sobre la renta", "las personas naturales residentes obligadas a declarar renta", "las sociedades extranjeras sin domicilio en el país"], None, None, None),
    ("opcion_multiple", "ET-370", "el agente responderá por la suma que está obligado a retener",
     "Si el agente de retención no realiza la retención, ¿qué consecuencia establece el artículo 370 del Estatuto Tributario?",
     ["el agente responderá por la suma que está obligado a retener o percibir", "el agente queda liberado y la obligación pasa exclusivamente al contribuyente", "el agente solo responde por los intereses de mora y no por el valor no retenido", "la DIAN debe devolver al contribuyente el valor no retenido"], None, None, None),
    ("opcion_multiple", "ET-373", "deducirán del total del impuesto sobre la renta y complementarios",
     "En su liquidación privada, ¿qué hacen los contribuyentes con el valor del impuesto sobre la renta que les haya sido retenido?",
     ["deducirán del total del impuesto sobre la renta y complementarios el valor del impuesto que les haya sido retenido", "lo sumarán al total del impuesto sobre la renta y complementarios", "lo restarán de su patrimonio líquido", "lo llevarán como mayor valor del costo de sus activos"], None, None, None),
    ("opcion_multiple", "ET-376", "deberán consignar el valor retenido",
     "¿Dónde y dentro de qué plazos deben consignar el valor retenido las personas o entidades obligadas a hacer la retención en la fuente?",
     ["en los lugares y dentro de los plazos que para tal efecto señale el Gobierno Nacional", "en los lugares y plazos que fije cada agente de retención en su reglamento interno", "en cualquier momento antes de presentar la declaración de renta anual", "únicamente cuando el beneficiario del pago lo solicite"], None, None, None),
    ("opcion_multiple", "ET-377", "causará intereses de mora",
     "¿Qué causa la no consignación de la retención en la fuente dentro de los plazos que indique el Gobierno?",
     ["intereses de mora", "la pérdida automática de la calidad de agente de retención", "una multa fija sin intereses", "el cobro de la retención directamente al contribuyente"], None, None, None),
    ("opcion_multiple", "ET-416", "no están sujetos a retención en la fuente",
     "¿Qué tratamiento tienen en materia de retención en la fuente el pago por la Nación y demás entidades de derecho público del principal, intereses, comisiones y demás gastos de empréstitos y títulos de deuda externa?",
     ["no están sujetos a retención en la fuente", "están sujetos a retención del 5%", "están sujetos a la retención general del 15%", "están sujetos a retención solo si el acreedor es persona natural"], None, None, None),
    ("opcion_multiple", "ET-382", "deberán presentar declaración mensual",
     "¿Con qué periodicidad deben los agentes de retención en la fuente presentar la declaración de las retenciones, según el artículo 382?",
     ["declaración mensual de las retenciones que debieron efectuar durante el respectivo mes", "declaración anual de las retenciones practicadas durante el año", "declaración bimestral de las retenciones practicadas", "declaración cuatrimestral de las retenciones practicadas"], None, None, None),
    ("opcion_multiple", "ET-396", "podrán aplicarse sobre el valor bruto del pago o abono en cuenta",
     "Para efectos de la retención en la fuente sobre rendimientos, ¿sobre qué base pueden aplicarse los porcentajes de retención que fije el Gobierno?",
     ["sobre el valor bruto del pago o abono en cuenta correspondiente al respectivo rendimiento", "sobre el valor neto del rendimiento, después de descontar los costos", "sobre la utilidad contable del contribuyente", "sobre el patrimonio líquido del beneficiario"], None, None, None),
    # articulo (3)
    ("articulo", "ET-367", "tiene por objeto conseguir en forma gradual",
     "¿Qué artículo del Estatuto Tributario establece que la retención en la fuente tiene por objeto conseguir en forma gradual que el impuesto se recaude, en lo posible, dentro del mismo ejercicio gravable en que se cause?", "367", "367", None, None),
    ("articulo", "ET-406", "Deberán retener a título de impuesto sobre la renta",
     "¿Qué artículo del Estatuto Tributario dispone que deben retener a título de impuesto sobre la renta quienes hagan pagos o abonos en cuenta por rentas sujetas a impuesto en Colombia a favor de determinados beneficiarios del exterior sin domicilio o residencia en el país?", "406", "406", None, None),
    ("articulo", "ET-419", "debe conservar el comprobante de consignación",
     "¿Qué artículo del Estatuto Tributario exige al contribuyente conservar el comprobante de consignación de lo retenido a título de impuesto sobre la renta, cuando lo pagado o abonado en cuenta al exterior constituye ingreso gravable en Colombia para su beneficiario?", "419", "419", None, None),
]

# --------------------------------------------------------------------------- RENTA PERSONAS NATURALES (25)
RENTA = [
    # cifra (14)
    ("cifra", "ET-206", "no exceda de 350 UVT",
     "El auxilio de cesantía y los intereses sobre cesantías son rentas de trabajo exentas siempre que el ingreso mensual promedio del trabajador en los seis últimos meses de vinculación laboral no exceda de cuántas UVT?", "350 UVT", "350", V, NV),
    ("cifra", "ET-206", "pago mensual que exceda de 1.000 UVT",
     "Desde el 1 de enero de 1998, las pensiones de jubilación, invalidez, vejez y sobrevivientes están gravadas solo en la parte del pago mensual que exceda de cuántas UVT (artículo 206)?", "1.000 UVT", "1000", V, NV),
    ("cifra", "ET-206", "limitada anualmente a setecientos noventa (790) UVT",
     "La renta exenta del veinticinco por ciento (25%) del valor total de los pagos laborales está limitada anualmente a cuántas UVT (artículo 206)?", "790", "790", V, NV),
    ("cifra", "ET-206", "Para los Jueces de la República el porcentaje exento",
     "Según el artículo 206, ¿qué porcentaje de su salario se considera exento como gastos de representación para los Jueces de la República?", "25%", "25", V, NV),
    ("cifra", "ET-336", "siempre que no excedan el cuarenta (40%)",
     "En la depuración de la cédula general, las rentas exentas y las deducciones especiales imputables no pueden exceder de qué porcentaje del resultado del numeral anterior (artículo 336, numeral 3)?", "40%", "40", V, NV),
    ("cifra", "ET-336", "mil trescientas cuarenta (1.340) UVT anuales",
     "En la cédula general, las rentas exentas y deducciones especiales no pueden exceder en todo caso de cuántas UVT anuales (artículo 336, numeral 3)?", "1.340", "1340", V, NV),
    ("cifra", "ET-336", "setenta y dos (72) UVT por dependiente",
     "Además del límite general de rentas exentas y deducciones, el trabajador puede deducir cuántas UVT por dependiente, hasta un máximo de cuatro dependientes (artículo 336)?", "72", "72", V, NV),
    ("cifra", "ET-336-1", "sesenta por ciento (60%) de los ingresos brutos",
     "Para las rentas de trabajo en las cuales procedan costos y gastos deducibles, estos se estiman en qué porcentaje de los ingresos brutos (artículo 336-1)?", "60%", "60", V, NV),
    ("cifra", "ET-387", "no supere dieciséis (16) UVT mensuales",
     "Para disminuir la base de retención, los pagos por salud del trabajador no pueden superar mensualmente cuántas UVT (artículo 387)?", "16", "16", V, NV),
    ("cifra", "ET-387", "máximo de treinta y dos (32) UVT mensuales",
     "Para disminuir la base de retención, la deducción mensual por concepto de dependientes tiene un máximo de cuántas UVT mensuales (artículo 387)?", "32", "32", V, NV),
    ("cifra", "ET-592", "inferiores a 1.400 UVT",
     "Entre los requisitos para que una persona natural no responsable del IVA no esté obligada a presentar declaración de renta, sus ingresos brutos del año deben ser inferiores a cuántas UVT (artículo 592)?", "1.400 UVT", "1400", V, NV),
    ("cifra", "ET-593", "por lo menos en un ochenta por ciento",
     "No presentan declaración de renta los asalariados cuyos ingresos brutos provengan por lo menos en qué porcentaje de pagos originados en una relación laboral o legal y reglamentaria, si cumplen los demás requisitos (artículo 593)?", "80%", "80", V, NV),
    ("cifra", "ET-594-3", "consumos mediante tarjeta de crédito durante el año gravable no excedan",
     "Para no estar obligado a declarar renta, los consumos mediante tarjeta de crédito durante el año gravable no deben exceder de cuántas UVT (artículo 594-3)?", "1.400 UVT", "1400", V, NV),
    ("cifra", "ET-387", "ingresos en el año menores a doscientas sesenta (260) UVT",
     "Para considerar dependiente al cónyuge o compañero permanente del contribuyente por ausencia de ingresos, sus ingresos en el año deben ser menores a cuántas UVT (artículo 387)?", "260", "260", V, NV),
    # opcion multiple (8)
    ("opcion_multiple", "ET-330", "tres (3) cédulas",
     "¿En cuántas cédulas se efectúa de modo independiente la depuración de las rentas de las personas naturales residentes, según el artículo 330?",
     ["tres (3) cédulas", "dos (2) cédulas", "cuatro (4) cédulas", "cinco (5) cédulas"], None, None, None),
    ("opcion_multiple", "ET-332", "No se podrá imputar en más de una cédula",
     "¿Qué regla establece el Estatuto Tributario sobre la imputación de una misma renta exenta o deducción entre las distintas cédulas?",
     ["No se podrá imputar en más de una cédula una misma renta exenta o deducción", "Se puede imputar libremente en todas las cédulas, sin límite alguno", "Se puede imputar en dos cédulas, a elección del contribuyente", "Solo se puede imputar en la cédula de pensiones"], None, None, None),
    ("opcion_multiple", "ET-333", "la base de renta presuntiva del contribuyente se comparará",
     "Para efectos de los artículos 188 y siguientes del Estatuto Tributario, ¿con qué renta se compara la base de renta presuntiva del contribuyente persona natural?",
     ["con la renta de la cédula general", "con la renta de la cédula de pensiones", "con la renta de la cédula de dividendos y participaciones", "con el patrimonio líquido del año anterior"], None, None, None),
    ("opcion_multiple", "ET-335", "Rentas de capital",
     "Para efectos de la cédula general, ¿qué se consideran rentas de capital según el artículo 335?",
     ["las obtenidas por concepto de intereses, rendimientos financieros, arrendamientos, regalías y explotación de la propiedad intelectual", "las provenientes de la relación laboral o legal y reglamentaria", "los dividendos y participaciones recibidos por socios y accionistas", "las pensiones de jubilación, invalidez, vejez y sobrevivientes"], None, None, None),
    ("opcion_multiple", "ET-337", "Son ingresos de esta cédula las pensiones",
     "Según el artículo 337 del Estatuto Tributario, ¿qué ingresos conforman la cédula de pensiones?",
     ["las pensiones de jubilación, invalidez, vejez, de sobrevivientes y sobre riesgos laborales", "los dividendos y participaciones recibidos por socios y accionistas", "los honorarios y compensaciones por servicios personales", "los intereses, rendimientos financieros y arrendamientos"], None, None, None),
    ("opcion_multiple", "ET-594", "reemplaza para todos los efectos",
     "Para los asalariados no declarantes, ¿qué efecto tiene el certificado de ingresos y retenciones, con el cumplimiento de los requisitos señalados en las normas legales?",
     ["reemplaza para todos los efectos, la declaración del impuesto sobre la renta y complementarios", "es un requisito adicional a la declaración del impuesto sobre la renta", "solo sirve como soporte de la declaración del IVA", "no tiene efecto alguno frente a la DIAN"], None, None, None),
    ("opcion_multiple", "ET-594-2", "no producirán efecto legal alguno",
     "¿Qué efecto legal tienen las declaraciones tributarias presentadas por los no obligados a declarar?",
     ["no producirán efecto legal alguno", "producen efecto legal como declaración válida", "producen efecto solo si incluyen saldo a favor", "suspenden el término de firmeza de la declaración"], None, None, None),
    ("opcion_multiple", "ET-343", "se conformarán dos subcédulas",
     "Para determinar la renta líquida cedular de dividendos y participaciones de personas naturales residentes, ¿cuántas subcédulas se conforman según el artículo 343?",
     ["dos subcédulas", "una subcédula", "tres subcédulas", "cuatro subcédulas"], None, None, None),
    # articulo (3)
    ("articulo", "ET-336-1", "podrá estimar topes indicativos",
     "¿Qué artículo del Estatuto Tributario faculta a la DIAN para estimar topes indicativos de costos y gastos deducibles en la cédula general del impuesto sobre la renta de personas naturales?", "336-1", "336-1", None, None),
    ("articulo", "ET-592", "Los contribuyentes personas naturales y sucesiones ilíquidas que no sean responsables",
     "¿Qué artículo del Estatuto Tributario enumera quiénes no están obligados a presentar declaración de renta y complementarios, entre ellos las personas naturales y sucesiones ilíquidas no responsables del IVA que no superen ciertos topes de ingresos brutos y patrimonio bruto?", "592", "592", V, NV),
    ("articulo", "ET-342", "Son ingresos de esta cédula los recibidos por concepto de dividendos",
     "¿Qué artículo del Estatuto Tributario establece que son ingresos de la cédula de dividendos y participaciones los recibidos por personas naturales residentes y sucesiones ilíquidas de causantes residentes, provenientes de sociedades y entidades nacionales y extranjeras?", "342", "342", None, None),
]

# --------------------------------------------------------------------------- UVT (10)
UVT = [
    ("cifra", "UVT-2024", "Fijar en cuarenta y siete mil sesenta y cinco pesos",
     "¿Cuál es el valor en pesos de la Unidad de Valor Tributario (UVT) para el año 2024?", "$47.065", "47065", 2024,
     "valor fijado por la Resolución DIAN 187 de 2023 para el año 2024"),
    ("cifra", "UVT-2025", "Fijar en cuarenta y nueve mil setecientos noventa y nueve pesos",
     "¿Cuál es el valor en pesos de la Unidad de Valor Tributario (UVT) para el año 2025?", "$49.799", "49799", 2025,
     "valor fijado por la Resolución DIAN 193 de 2024 para el año 2025"),
    ("cifra", "UVT-2026", "Fijar en cincuenta y dos mil trescientos setenta y cuatro pesos",
     "¿Cuál es el valor en pesos de la Unidad de Valor Tributario (UVT) para el año 2026?", "$52.374", "52374", 2026,
     "valor fijado por la Resolución DIAN 238 de 2025 para el año 2026"),
    ("cifra", "ET-868", "El valor en pesos de la UVT será de veinte mil pesos",
     "Según el artículo 868 del Estatuto Tributario, ¿cuál es el valor en pesos de la UVT en el año base 2006?", "$20.000.00", "20000", 2006,
     "valor del año base 2006 establecido en el artículo 868 del Estatuto Tributario"),
    ("cifra", "UVT-2024", "RESOLUCIÓN 187 DE 2023",
     "¿Qué número tiene la resolución de la DIAN de 2023 que fijó el valor de la UVT aplicable para el año 2024?", "187", "187", 2024,
     "resolución que fija la UVT del año 2024"),
    ("cifra", "UVT-2026", "RESOLUCIÓN 000238 DE 2025",
     "¿Qué número tiene la resolución de la DIAN de 2025 que fijó el valor de la UVT aplicable para el año 2026?", "000238", "238", 2026,
     "resolución que fija la UVT del año 2026"),
    ("opcion_multiple", "ET-868", "publicará mediante Resolución antes del primero",
     "Según el artículo 868 del Estatuto Tributario, ¿cuándo debe el Director General de la DIAN publicar mediante resolución el valor de la UVT aplicable para el año gravable siguiente?",
     ["antes del primero (1) de enero de cada año", "antes del primero (1) de julio de cada año", "dentro de los tres meses siguientes al inicio del año gravable", "después del 31 de marzo de cada año"], None, None, None),
    ("opcion_multiple", "ET-868", "se reajustará anualmente en la variación",
     "¿En la variación de qué índice se reajusta anualmente el valor de la UVT, según el artículo 868 del Estatuto Tributario?",
     ["índice de precios al consumidor para ingresos medios", "índice de precios al productor", "tasa representativa del mercado", "salario mínimo legal mensual vigente"], None, None, None),
    ("opcion_multiple", "ET-868", "Si no lo publicare oportunamente",
     "Si la DIAN no publica oportunamente el valor de la UVT aplicable para el año gravable siguiente, ¿qué ocurre según el artículo 868 del Estatuto Tributario?",
     ["el contribuyente aplicará el aumento autorizado", "se mantiene el valor de la UVT del año anterior sin reajuste", "se aplica el valor del salario mínimo legal mensual", "se suspende la aplicación de las cifras expresadas en UVT"], None, None, None),
    ("articulo", "ET-868", "se crea la unidad de Valor Tributario",
     "¿Qué artículo del Estatuto Tributario crea la Unidad de Valor Tributario (UVT)?", "868", "868", None, None),
]

TAX = IVA + RET + RENTA + UVT

# --------------------------------------------------------------------------- CALCULO (21)
# Cada item (dict):
#  fuente_id, ini, fin : fragmento principal = texto[ini : fin+len(fin)] (offsets sobre el `texto` del corpus)
#  extras : lista de (fuente_id, ini, fin) para fragmentos adicionales (p. ej. resolucion de la UVT)
#  pregunta, formula, variables, literal_de, anio, nota
# Las variables que NO estan en literal_de son datos de la pregunta y su monto debe aparecer en el texto.
NV_UVT = {
    2024: "UVT fijada por la Resolución DIAN 187 de 2023 para el año 2024",
    2025: "UVT fijada por la Resolución DIAN 193 de 2024 para el año 2025",
    2026: "UVT fijada por la Resolución DIAN 238 de 2025 para el año 2026",
}
UVT_FR = {
    2024: ("UVT-2024", "Fijar en cuarenta y siete mil sesenta y cinco pesos", "que regirá durante el año 2024."),
    2025: ("UVT-2025", "Fijar en cuarenta y nueve mil setecientos noventa y nueve pesos", "que regirá durante el año 2025."),
    2026: ("UVT-2026", "Fijar en cincuenta y dos mil trescientos setenta y cuatro pesos", "que regirá durante el año 2026"),
}
_R = "Responda en pesos, sin redondear."
_G468 = ("ET-468", "La tarifa general del impuesto sobre las ventas es del diecinueve", "contempladas en este título.")
_T = "(texto vigente del Estatuto Tributario en 2026)"

CALCULO = [
    # ---- iva (8)
    dict(fuente_id="ET-468", ini=_G468[1], fin=_G468[2], extras=[],
         pregunta="Un responsable del IVA vende en 2026 un bien gravado con la tarifa general, con una base gravable de $2.500.000. "
                  "Aplicando la tarifa general del artículo 468 del Estatuto Tributario " + _T + ", ¿cuánto IVA se genera por la venta? " + _R,
         formula="base * tasa", variables={"base": 2500000, "tasa": 0.19}, literal_de={"tasa": "19%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-468", ini=_G468[1], fin=_G468[2], extras=[],
         pregunta="Un responsable del IVA vende en 2026 un bien gravado con la tarifa general, con una base gravable de $3.200.000. "
                  "Con la tarifa general del artículo 468 del Estatuto Tributario " + _T + ", ¿cuál es el precio total que paga el comprador, "
                  "es decir, la base gravable más el IVA? " + _R,
         formula="base * (1 + tasa)", variables={"base": 3200000, "tasa": 0.19}, literal_de={"tasa": "19%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-468", ini=_G468[1], fin=_G468[2], extras=[],
         pregunta="En 2026 un responsable del IVA vende 12 unidades de un bien gravado con la tarifa general, a $145.000 cada unidad (sin incluir IVA). "
                  "Con la tarifa general del artículo 468 del Estatuto Tributario " + _T + ", ¿cuánto IVA se genera en total por la venta de las 12 unidades? " + _R,
         formula="unidades * precio * tasa", variables={"unidades": 12, "precio": 145000, "tasa": 0.19},
         literal_de={"tasa": "19%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-468-3", ini="los siguientes servicios quedan gravados", fin="2. El seguro agropecuario.", extras=[],
         pregunta="Una aseguradora cobra en 2026 una prima de $4.000.000 por un seguro agropecuario, que es un servicio gravado con la tarifa del artículo 468-3 "
                  "del Estatuto Tributario " + _T + ". Si la prima es la base gravable, ¿cuánto IVA se genera? " + _R,
         formula="prima * tasa", variables={"prima": 4000000, "tasa": 0.05}, literal_de={"tasa": "5%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-468-1", ini="Los siguientes bienes están gravados con la tarifa del cinco", fin="excepto el utilizado para la siembra.", extras=[],
         pregunta="En 2026 se vende trigo que no se utilizará para la siembra, por una base gravable de $30.000.000. El trigo (partida 10.01) está en la lista del "
                  "artículo 468-1 del Estatuto Tributario " + _T + ". ¿Cuánto IVA se genera con la tarifa de ese artículo? " + _R,
         formula="base * tasa", variables={"base": 30000000, "tasa": 0.05}, literal_de={"tasa": "5%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-437", ini="1. Que en el año anterior o en el año en curso hubieren obtenido ingresos brutos totales", fin="inferiores a 3.500 UVT.",
         extras=[UVT_FR[2026]],
         pregunta="Una de las condiciones del parágrafo 3 del artículo 437 del Estatuto Tributario para no ser responsable del IVA es que los ingresos brutos totales "
                  "de la actividad sean inferiores a un número de UVT. Exprese ese tope en pesos para el año 2026, con el valor de la UVT de 2026, "
                  "sin aplicar redondeo. " + _R,
         formula="uvt_tope * uvt", variables={"uvt_tope": 3500, "uvt": 52374}, literal_de={"uvt_tope": "3.500 UVT", "uvt": "$52.374"},
         anio=2026, nota=NV_UVT[2026] + "; texto del artículo vigente consultado el 2026-12-02"),
    dict(fuente_id="ET-437", ini="Los límites de que trata el parágrafo 3 de este artículo serán 4.000 UVT", fin="contratos con el Estado.", extras=[UVT_FR[2025]],
         pregunta="Para los prestadores de servicios personas naturales que derivan sus ingresos de contratos con el Estado, los límites del parágrafo 3 del artículo 437 "
                  "del Estatuto Tributario se expresan en un número de UVT. Convierta ese límite a pesos para el año 2025, con el valor de la UVT de 2025, "
                  "sin aplicar redondeo. " + _R,
         formula="uvt_limite * uvt", variables={"uvt_limite": 4000, "uvt": 49799}, literal_de={"uvt_limite": "4.000 UVT", "uvt": "$49.799"},
         anio=2025, nota=NV_UVT[2025] + "; texto del artículo vigente consultado el 2026-12-02"),
    dict(fuente_id="ET-457-1", ini="Cuando se trate de la venta de salvamentos", fin="valor de enajenación del bien.", extras=[_G468],
         pregunta="En 2026 una compañía de seguros generales vende, por $20.000.000, el salvamento de un vehículo automotor siniestrado por hurto e indemnizado por esa compañía. "
                  "Con la base gravable presunta del parágrafo 2 del artículo 457-1 y la tarifa general del IVA del artículo 468 del Estatuto Tributario " + _T +
                  ", ¿cuánto IVA se genera por la venta? " + _R,
         formula="valor * porcentaje_base * tasa", variables={"valor": 20000000, "porcentaje_base": 0.7, "tasa": 0.19},
         literal_de={"porcentaje_base": "70%", "tasa": "19%"}, anio=2026, nota=NV),
    # ---- retencion (6)
    dict(fuente_id="ET-398", ini="Los ingresos que obtengan las personas naturales por concepto de la enajenación de activos fijos", fin="del valor de la enajenación.", extras=[],
         pregunta="En 2026 una persona natural enajena un activo fijo (un vehículo automotor) por $85.000.000. Con la retención en la fuente del artículo 398 del Estatuto Tributario "
                  + _T + ", ¿cuál es el valor de la retención? " + _R,
         formula="valor * tasa", variables={"valor": 85000000, "tasa": 0.01}, literal_de={"tasa": "1%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-392", ini="La tarifa de retención en la fuente para los honorarios y comisiones, percibidos", fin="valor del correspondiente pago o abono en cuenta.", extras=[],
         pregunta="En 2026 una persona jurídica paga honorarios de $4.200.000 a un contribuyente no obligado a presentar declaración de renta y complementarios. "
                  "Con la tarifa del artículo 392 del Estatuto Tributario " + _T + " para esos contribuyentes, ¿cuánto debe retener en la fuente? " + _R,
         formula="pago * tasa", variables={"pago": 4200000, "tasa": 0.1}, literal_de={"tasa": "10%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-392", ini="La tarifa de retención en la fuente para los servicios percibidos por los contribuyentes no obligados", fin="valor del correspondiente pago o abono en cuenta.", extras=[],
         pregunta="En 2026 una persona jurídica paga $3.500.000 por un servicio (no honorarios) a un contribuyente no obligado a presentar declaración de renta y complementarios. "
                  "Con la tarifa del artículo 392 del Estatuto Tributario " + _T + " para los servicios percibidos por esos contribuyentes, ¿cuánto debe retener en la fuente? " + _R,
         formula="pago * tasa", variables={"pago": 3500000, "tasa": 0.06}, literal_de={"tasa": "6%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-392", ini="Los servicios integrales de salud que involucran servicios calificados", fin="a la tarifa del dos por ciento (2%).", extras=[],
         pregunta="En 2026 una Institución Prestadora de Salud (IPS) cobra $12.000.000 por servicios integrales de salud (hospitalización, radiología, medicamentos y exámenes de laboratorio) "
                  "prestados a un usuario. Con la tarifa de retención del artículo 392 del Estatuto Tributario " + _T + " para esos servicios, ¿cuánto se debe retener en la fuente? " + _R,
         formula="pago * tasa", variables={"pago": 12000000, "tasa": 0.02}, literal_de={"tasa": "2%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-414", ini="La retención en la fuente aplicable a los pagos al exterior por concepto de arrendamiento de maquinaria", fin="será del 2% del respectivo pago.", extras=[],
         pregunta="En 2026 un constructor colombiano paga al exterior $60.000.000 por el arrendamiento de maquinaria para construcción de obras civiles, en desarrollo de un contrato "
                  "objeto de licitación pública internacional. Con el artículo 414 del Estatuto Tributario " + _T + ", ¿cuánto debe retener en la fuente? " + _R,
         formula="pago * tasa", variables={"pago": 60000000, "tasa": 0.02}, literal_de={"tasa": "2%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-412", ini="Cuando los contratistas sean sociedades u otras entidades extranjeras sin domicilio", fin="será del uno por ciento (1%).", extras=[],
         pregunta="En 2026 el contratante de un contrato \"llave en mano\" paga $240.000.000 a una sociedad extranjera sin domicilio en el país, que es la contratista. "
                  "Con la tarifa del artículo 412 del Estatuto Tributario " + _T + " para esos contratistas, ¿cuánto debe retener en la fuente sobre ese pago? " + _R,
         formula="pago * tasa", variables={"pago": 240000000, "tasa": 0.01}, literal_de={"tasa": "1%"}, anio=2026, nota=NV),
    # ---- renta_pn (4)
    dict(fuente_id="ET-206", ini="10. El veinticinco por ciento (25%) del valor total de los pagos laborales", fin="setecientos noventa (790) UVT.", extras=[],
         pregunta="Para el año gravable 2026, el valor total de los pagos laborales de un trabajador, una vez detraídos los ingresos no constitutivos de renta, las deducciones y las demás rentas exentas, "
                  "es de $52.000.000. Según el numeral 10 del artículo 206 del Estatuto Tributario " + _T + ", ¿cuál es el valor de la renta exenta del 25%? "
                  "Suponga que el resultado no supera el límite anual en UVT del numeral. " + _R,
         formula="pagos * porcentaje", variables={"pagos": 52000000, "porcentaje": 0.25}, literal_de={"porcentaje": "25%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-206", ini="10. El veinticinco por ciento (25%) del valor total de los pagos laborales", fin="setecientos noventa (790) UVT.", extras=[UVT_FR[2025]],
         pregunta="El numeral 10 del artículo 206 del Estatuto Tributario limita anualmente la renta exenta del 25% de los pagos laborales a un número de UVT. "
                  "Exprese ese límite en pesos para el año 2025, con el valor de la UVT de 2025, sin aplicar redondeo. " + _R,
         formula="uvt_limite * uvt", variables={"uvt_limite": 790, "uvt": 49799}, literal_de={"uvt_limite": "790", "uvt": "$49.799"},
         anio=2025, nota=NV_UVT[2025] + "; texto del artículo vigente consultado el 2026-12-02"),
    dict(fuente_id="ET-336", ini="3. Al valor resultante podrán restarse todas las rentas exentas", fin="UVT anuales.", extras=[],
         pregunta="Para el año gravable 2026, en la depuración de la cédula general de una persona natural, el resultado de restar los ingresos no constitutivos de renta de los ingresos "
                  "(numeral 2 del artículo 336 del Estatuto Tributario) es de $80.000.000. Según el numeral 3 de ese artículo " + _T + ", ¿cuál es el valor máximo, en pesos, que pueden "
                  "sumar las rentas exentas y deducciones especiales imputables a la cédula, sin considerar el tope anual en UVT (que en este caso no se alcanza)? " + _R,
         formula="resultado * porcentaje", variables={"resultado": 80000000, "porcentaje": 0.4}, literal_de={"porcentaje": "40%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-336", ini="3. Al valor resultante podrán restarse todas las rentas exentas", fin="UVT anuales.", extras=[UVT_FR[2026]],
         pregunta="El numeral 3 del artículo 336 del Estatuto Tributario fija un tope anual en UVT para las rentas exentas y deducciones especiales de la cédula general. "
                  "Exprese ese tope en pesos para el año 2026, con el valor de la UVT de 2026, sin aplicar redondeo. " + _R,
         formula="uvt_tope * uvt", variables={"uvt_tope": 1340, "uvt": 52374}, literal_de={"uvt_tope": "1.340", "uvt": "$52.374"},
         anio=2026, nota=NV_UVT[2026] + "; texto del artículo vigente consultado el 2026-12-02"),
    # ---- uvt (3): el numero de UVT lo da la pregunta; solo el valor de la UVT viene de la resolucion
    dict(fuente_id="UVT-2024", ini=UVT_FR[2024][1], fin=UVT_FR[2024][2], extras=[],
         pregunta="Convierta 2.000 UVT a pesos usando el valor de la Unidad de Valor Tributario fijado por la DIAN para el año 2024 (Resolución 187 de 2023). " + _R,
         formula="n_uvt * uvt", variables={"n_uvt": 2000, "uvt": 47065}, literal_de={"uvt": "$47.065"}, anio=2024, nota=NV_UVT[2024]),
    dict(fuente_id="UVT-2025", ini=UVT_FR[2025][1], fin=UVT_FR[2025][2], extras=[],
         pregunta="Un contribuyente tiene dos montos expresados en UVT: uno de 1.250 UVT y otro de 800 UVT. Exprese la suma de ambos en pesos con el valor de la UVT fijado "
                  "por la DIAN para el año 2025 (Resolución 193 de 2024). " + _R,
         formula="(monto_a + monto_b) * uvt", variables={"monto_a": 1250, "monto_b": 800, "uvt": 49799}, literal_de={"uvt": "$49.799"}, anio=2025, nota=NV_UVT[2025]),
    dict(fuente_id="UVT-2026", ini=UVT_FR[2026][1], fin=UVT_FR[2026][2], extras=[],
         pregunta="Un tope de 1.000 UVT ya fue utilizado en 250 UVT. Exprese en pesos lo que queda disponible, es decir, 1.000 UVT menos 250 UVT, con el valor de la UVT fijado "
                  "por la DIAN para el año 2026 (Resolución 238 de 2025). " + _R,
         formula="(tope - usado) * uvt", variables={"tope": 1000, "usado": 250, "uvt": 52374}, literal_de={"uvt": "$52.374"}, anio=2026, nota=NV_UVT[2026]),
]


# --------------------------------------------------------------------------- NUEVAS (29): ids EVAL-172 en adelante
# Preguntas agregadas en la revision "solo impuestos". Fragmento = texto[ini : fin+len(fin)] (offsets sobre el corpus).
# Cada item (dict): tipo, fid, ini, fin, pregunta, resp (cifra/articulo: respuesta; opcion_multiple: [correcta, d1, d2, d3]),
# norm (cifra/articulo), anio, nota.
_TV = " (texto vigente del Estatuto Tributario en 2026)"
NUEVAS = [
    # ---- renta_pn
    dict(tipo="cifra", fid="ET-592", ini="1. Los contribuyentes personas naturales y sucesiones ilíquidas que no sean responsables", fin="no exceda de 4.500 UVT.",
         pregunta="Entre los requisitos para que una persona natural no responsable del IVA no esté obligada a presentar declaración de renta, su patrimonio bruto en el último día del año gravable no debe exceder de cuántas UVT (artículo 592, numeral 1)?" + _TV,
         resp="4.500 UVT", norm="4500", anio=V, nota=NV),
    dict(tipo="cifra", fid="ET-206", ini="9. Los gastos de representación de los rectores y profesores de universidades públicas", fin="del cincuenta (50%) de su salario.",
         pregunta="Según el artículo 206, ¿qué porcentaje de su salario es el máximo de los gastos de representación de los rectores y profesores de universidades públicas que se consideran rentas de trabajo exentas?" + _TV,
         resp="50%", norm="50", anio=V, nota=NV),
    dict(tipo="cifra", fid="ET-206", ini="Cuando el salario mensual promedio a que se refiere este numeral", fin="Entre 350UVT Y410UVT el 90%",
         pregunta="Para el auxilio de cesantía y los intereses sobre cesantías (artículo 206, numeral 4), cuando el salario mensual promedio de los últimos seis meses de vinculación laboral está entre 350 UVT y 410 UVT, ¿qué porcentaje del auxilio es parte no gravada?" + _TV,
         resp="90%", norm="90", anio=V, nota=NV),
    dict(tipo="cifra", fid="ET-388", ini="2. Las deducciones a que se refiere el artículo 387", fin="ingresos no constitutivos de renta ni ganancia ocasional imputables.",
         pregunta="Para obtener la base de retención en la fuente sobre pagos por rentas de trabajo a personas naturales (artículo 388, numeral 2), la suma total de deducciones y rentas exentas no puede superar qué porcentaje del resultado de restar del pago los ingresos no constitutivos de renta ni ganancia ocasional imputables?" + _TV,
         resp="40%", norm="40", anio=V, nota=NV),
    dict(tipo="opcion_multiple", fid="ET-387", ini="PARÁGRAFO 2o. DEFINICIÓN DE DEPENDIENTES.", fin="hasta 18 años de edad.",
         pregunta="Según el parágrafo 2 del artículo 387 del Estatuto Tributario, ¿hasta qué edad los hijos del contribuyente tienen, sin otra condición, la calidad de dependientes?" + _TV,
         resp=["hasta 18 años de edad", "hasta 16 años de edad", "hasta 21 años de edad", "hasta 23 años de edad"], anio=V, nota=NV),
    dict(tipo="opcion_multiple", fid="ET-331", ini="Las pérdidas de las rentas líquidas cedulares", fin="artículo 330 de este Estatuto.",
         pregunta="Al determinar la renta líquida gravable de las personas naturales residentes, ¿qué tratamiento dan las pérdidas de las rentas líquidas cedulares según el artículo 331 del Estatuto Tributario?",
         resp=["no se sumarán para efectos de determinar la renta líquida gravable", "se restan de las rentas líquidas de las demás cédulas sin límite alguno", "se suman con signo negativo a la renta líquida gravable", "se trasladan automáticamente a la cédula de pensiones"], anio=None, nota=None),
    dict(tipo="opcion_multiple", fid="ET-336", ini="5.2. Que la adquisición del bien", fin="requisitos exigibles para este sistema de facturación.",
         pregunta="Para la deducción por adquisiciones de bienes y servicios de la cédula general (artículo 336, numeral 5), ¿con qué documento debe estar soportada la adquisición?",
         resp=["factura electrónica de venta con validación previa", "cuenta de cobro firmada por el proveedor", "tiquete de caja registradora impreso", "remisión de mercancía firmada por el comprador"], anio=None, nota=None),
    dict(tipo="opcion_multiple", fid="ET-387", ini="En el caso de trabajadores que tengan derecho a la deducción por intereses", fin="en la forma que indique el reglamento.",
         pregunta="Según el artículo 387 del Estatuto Tributario, cuando el trabajador tiene derecho a la deducción por intereses o corrección monetaria en préstamos para adquisición de vivienda, ¿cómo se disminuye su base de retención?",
         resp=["proporcionalmente en la forma que indique el reglamento", "en el total de los intereses pagados en el mes, sin limitación alguna", "en un valor fijo que la DIAN establece cada año", "solo al presentar la declaración de renta del año"], anio=None, nota=None),
    dict(tipo="opcion_multiple", fid="ET-593", ini="PARAGRAFO 2o. Dentro de los ingresos que sirven de base", fin="loterías, rifas, apuestas o similares.",
         pregunta="Para el cómputo del porcentaje de ingresos laborales del artículo 593 del Estatuto Tributario (asalariados no obligados a declarar), ¿cuál de los siguientes ingresos no debe incluirse, según su parágrafo 2?",
         resp=["los provenientes de loterías, rifas, apuestas o similares", "los salarios y demás pagos de la relación laboral", "las pensiones de jubilación, vejez, invalidez y muerte", "los honorarios por servicios personales"], anio=None, nota=None),
    dict(tipo="articulo", fid="ET-334", ini="Para efectos del control de los costos y gastos", fin="para efectos de su aceptación.",
         pregunta="¿Qué artículo del Estatuto Tributario dispone que la DIAN adelantará programas de fiscalización para verificar el cumplimiento de los criterios establecidos para la aceptación de los costos y gastos?",
         resp="334", norm="334", anio=None, nota=None),
    dict(tipo="articulo", fid="ET-329", ini="El impuesto sobre la renta y complementarios de las personas naturales residentes en el país", fin="en el presente título.",
         pregunta="¿Qué artículo del Estatuto Tributario dispone que el impuesto sobre la renta y complementarios de las personas naturales residentes en el país se calcula y ajusta de conformidad con las reglas dispuestas en el título de determinación del impuesto de esas personas?",
         resp="329", norm="329", anio=None, nota=None),
    # ---- retencion
    dict(tipo="cifra", fid="ET-366-1", ini="el Gobierno Nacional podrá señalar porcentajes de retención", fin="provenientes del exterior en moneda extranjera,",
         pregunta="Para ingresos constitutivos de renta o ganancia ocasional provenientes del exterior en moneda extranjera, ¿qué porcentaje del respectivo pago o abono en cuenta no pueden superar los porcentajes de retención en la fuente que señale el Gobierno Nacional (artículo 366-1)?" + _TV,
         resp="30%", norm="30", anio=V, nota=NV),
    dict(tipo="cifra", fid="ET-401", ini="Sin perjuicio de lo previsto en el artículo 398", fin="será el 3.5%.",
         pregunta="En la retención sobre otros ingresos tributarios (artículo 401), ¿cuál es la tarifa de retención en la fuente para los pagos o abonos en cuenta percibidos por contribuyentes no obligados a presentar declaración de renta?" + _TV,
         resp="3.5%", norm="3.5", anio=V, nota=NV),
    dict(tipo="opcion_multiple", fid="ET-382", ini="Los agentes de retención en la fuente deberán presentar", fin="artículos 604 al 606, inclusive.",
         pregunta="Según el artículo 382 del Estatuto Tributario, ¿con qué periodicidad deben los agentes de retención en la fuente presentar la declaración de las retenciones que debieron efectuar?",
         resp=["declaración mensual", "declaración bimestral", "declaración cuatrimestral", "declaración anual"], anio=None, nota=None),
    dict(tipo="opcion_multiple", fid="ET-401-4", ini="Los pagos o abonos en cuenta susceptibles de constituir ingreso tributario a favor de las personas naturales no responsables de IVA", fin="por impuesto de renta.",
         pregunta="Los pagos a personas naturales no responsables de IVA por actividades ordinarias, provenientes de transferencias a través de proveedores de servicios de pago, agregadores, entidades adquirentes o pagadoras, ¿qué tratamiento reciben en la retención en la fuente por impuesto de renta (artículo 401-4)?",
         resp=["no estarán sujetos a retención en la fuente por impuesto de renta", "estarán sujetos a retención solo si superan el tope anual de ingresos", "estarán sujetos a retención únicamente a cargo del proveedor de servicios de pago", "estarán sujetos a retención en la fuente a título de impuesto sobre las ventas"], anio=None, nota=None),
    dict(tipo="articulo", fid="ET-368", ini="Son agentes de retención o de percepción", fin="las comunidades organizadas,",
         pregunta="¿Qué artículo del Estatuto Tributario enumera quiénes son agentes de retención o de percepción (entidades de derecho público, fondos de inversión, consorcios, entre otros)?",
         resp="368", norm="368", anio=None, nota=None),
    # ---- iva
    dict(tipo="cifra", fid="ET-476", ini="La publicidad en las emisoras de radio", fin="se regirán por la regla general.",
         pregunta="La publicidad en las emisoras de radio está excluida del IVA cuando sus ventas son inferiores a cuántas UVT al 31 de diciembre del año inmediatamente anterior (artículo 476, numeral 31)?" + _TV,
         resp="30.000 UVT", norm="30000", anio=V, nota=NV),
    dict(tipo="cifra", fid="ET-463", ini="Cuando se trate de operaciones efectuadas fuera del territorio departamental", fin="Departamento Administrativo Nacional de Estadística -DANE-.",
         pregunta="En el IVA de los licores de producción nacional, cuando las operaciones se efectúan fuera del territorio departamental donde se han producido, ¿qué porcentaje del precio promedio nacional al detal fijado semestralmente por el DANE es la base gravable mínima (artículo 463)?" + _TV,
         resp="30%", norm="30", anio=V, nota=NV),
    dict(tipo="opcion_multiple", fid="ET-496", ini="Cuando se trate de responsables que deban declarar bimestralmente", fin="y solicitarse en la declaración del período en el cual se haya efectuado su contabilización.",
         pregunta="Para los responsables del IVA que declaran bimestralmente, ¿en qué períodos pueden contabilizarse los impuestos descontables, según el artículo 496 del Estatuto Tributario?",
         resp=["en el período fiscal correspondiente a la fecha de su causación, o en uno de los tres períodos bimestrales inmediatamente siguientes", "únicamente en el período fiscal correspondiente a la fecha de su causación", "en el período fiscal correspondiente a la fecha de su causación, o en uno de los seis períodos bimestrales inmediatamente siguientes", "en cualquier período del año gravable siguiente al de su causación"], anio=None, nota=None),
    dict(tipo="articulo", fid="ET-447", ini="En la venta y prestación de servicios, la base gravable será el valor total de la operación", fin="de contado o a crédito,",
         pregunta="¿Qué artículo del Estatuto Tributario establece que, en la venta y prestación de servicios, la base gravable del IVA es el valor total de la operación, sea de contado o a crédito?",
         resp="447", norm="447", anio=None, nota=None),
    # ---- uvt
    dict(tipo="cifra", fid="UVT-2025", ini="RESOLUCIÓN 000193 DE 2024", fin="Diario Oficial No. 52.961 de 5 de diciembre de 2024",
         pregunta="¿Qué número tiene la resolución de la DIAN de 2024 que fijó el valor de la UVT aplicable para el año 2025?",
         resp="000193", norm="193", anio=2025, nota="resolución que fija la UVT del año 2025"),
    dict(tipo="cifra", fid="UVT-2026", ini='la variación del índice de precios al consumidor para "clase media"', fin="fue de 5.17%.",
         pregunta="Según la Resolución 238 de 2025 de la DIAN, que fijó la UVT para el año 2026, ¿cuál fue la variación del índice de precios al consumidor para \"clase media\" entre el 1 de octubre de 2025 y el 1 de octubre de 2024?",
         resp="5.17%", norm="5.17", anio=2026, nota="dato de la Resolución DIAN 238 de 2025, que fija la UVT del año 2026"),
    dict(tipo="opcion_multiple", fid="ET-868", ini="c) Se aproximará al múltiplo de mil más cercano", fin="superior a diez mil pesos ($10.000).",
         pregunta="Según el procedimiento de aproximaciones del artículo 868 del Estatuto Tributario para convertir valores en UVT a pesos, ¿a qué se aproxima el resultado cuando es superior a diez mil pesos?",
         resp=["al múltiplo de mil más cercano", "al múltiplo de cien más cercano", "al múltiplo de diez mil más cercano", "al número entero más próximo"], anio=None, nota=None),
]

_RN = "Responda en pesos, sin redondear."
_N26 = NV_UVT[2026] + "; texto del artículo vigente consultado el 2026-12-02"
CALCULO_NUEVOS = [
    # ---- renta_pn (3)
    dict(fuente_id="ET-336", ini="podrán solicitar como deducción en el impuesto sobre la renta", fin="uno por ciento (1%) del valor de las adquisiciones", extras=[],
         pregunta="Para el año gravable 2026, una persona natural que declara ingresos de la cédula general adquirió bienes y servicios por $8.000.000, que cumplen todos los requisitos del numeral 5 del artículo 336 del Estatuto Tributario " + _T +
                  ". Suponga que el resultado no supera el tope anual en UVT del numeral. ¿Cuál es el valor de la deducción por adquisiciones que puede solicitar? " + _RN,
         formula="compras * porcentaje", variables={"compras": 8000000, "porcentaje": 0.01}, literal_de={"porcentaje": "1%"}, anio=2026, nota=NV),
    dict(fuente_id="ET-592", ini="1. Los contribuyentes personas naturales y sucesiones ilíquidas que no sean responsables", fin="no exceda de 4.500 UVT.", extras=[UVT_FR[2026]],
         pregunta="Uno de los requisitos del numeral 1 del artículo 592 del Estatuto Tributario para no estar obligado a declarar renta es que el patrimonio bruto en el último día del año no exceda de un número de UVT. "
                  "Exprese ese tope en pesos para el año 2026, con el valor de la UVT de 2026, sin aplicar redondeo. " + _RN,
         formula="uvt_tope * uvt", variables={"uvt_tope": 4500, "uvt": 52374}, literal_de={"uvt_tope": "4.500 UVT", "uvt": "$52.374"},
         anio=2026, nota=_N26),
    dict(fuente_id="ET-336", ini="Sin perjuicio de lo establecido en el inciso 2 del artículo 387", fin="máximo de cuatro (4) dependientes.", extras=[UVT_FR[2026]],
         pregunta="Para el año gravable 2026, un trabajador tiene 3 dependientes. Según el artículo 336 del Estatuto Tributario, puede deducir, en adición al límite general, un número de UVT por dependiente hasta un máximo de cuatro dependientes. "
                  "Con el valor de la UVT de 2026, ¿cuánto suma esa deducción adicional por sus 3 dependientes, en pesos y sin aplicar redondeo? " + _RN,
         formula="dependientes * uvt_dep * uvt", variables={"dependientes": 3, "uvt_dep": 72, "uvt": 52374}, literal_de={"uvt_dep": "72", "uvt": "$52.374"},
         anio=2026, nota=_N26),
    # ---- retencion (1)
    dict(fuente_id="ET-395", ini="El gobierno determinará los porcentajes de retención en la fuente", fin="respectivo pago o abono en cuenta.", extras=[],
         pregunta="En 2026 una persona jurídica paga a un tercero rendimientos financieros (intereses) por $20.000.000. Con el límite máximo de retención en la fuente del artículo 395 del Estatuto Tributario " + _T +
                  ", ¿cuál es el valor máximo que podría retenerse sobre ese pago? " + _RN,
         formula="pago * tasa", variables={"pago": 20000000, "tasa": 0.15}, literal_de={"tasa": "15%"}, anio=2026, nota=NV),
    # ---- iva (1)
    dict(fuente_id="ET-486", ini="PARÁGRAFO. Habrá lugar al ajuste de que trata este artículo en el caso de pérdidas, hurto o castigo de inventario", fin="inventario inicial más las compras.", extras=[],
         pregunta="En 2026 un responsable del IVA tiene un inventario inicial de $60.000.000 y realizó compras en el período por $140.000.000. Según el parágrafo del artículo 486 del Estatuto Tributario " + _T +
                  ", no hay lugar al ajuste de los impuestos descontables por pérdidas de bienes de fácil destrucción o pérdida si la pérdida no excede de un porcentaje de la suma del inventario inicial más las compras. "
                  "¿Cuál es el valor máximo de la pérdida, en pesos, que no genera ajuste? " + _RN,
         formula="(inventario + compras) * porcentaje", variables={"inventario": 60000000, "compras": 140000000, "porcentaje": 0.03},
         literal_de={"porcentaje": "3%"}, anio=2026, nota=NV),
    # ---- uvt (1)
    dict(fuente_id="UVT-2025", ini=UVT_FR[2025][1], fin=UVT_FR[2025][2], extras=[UVT_FR[2026]],
         pregunta="Según las resoluciones de la DIAN que fijaron la UVT para los años 2025 (Resolución 193 de 2024) y 2026 (Resolución 238 de 2025), ¿cuántos pesos aumentó el valor de la UVT de 2026 con respecto al de 2025? " + _RN,
         formula="uvt_2026 - uvt_2025", variables={"uvt_2026": 52374, "uvt_2025": 49799}, literal_de={"uvt_2026": "$52.374", "uvt_2025": "$49.799"},
         anio=2026, nota=NV_UVT[2026] + " y " + NV_UVT[2025]),
]
