# -*- coding: utf-8 -*-
"""Lote 14: retencion - conceptos y tarifas (40 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("Le compré café pergamino a un campesino que no declara renta. ¿Qué retención le hago?",
"""**El 3,5%.**

El art. 401 del ET, inciso 2: sin perjuicio de lo previsto en el art. 398, la tarifa de retención en la fuente para los pagos o abonos en cuenta a que se refiere ese artículo, **percibidos por contribuyentes no obligados a presentar declaración de renta**, será del **3,5%**.

**Y el mismo inciso precisa** que para "compras de **café pergamino tipo Federación**" se aplican "las disposiciones que regulan las correspondientes retenciones".

**Ejemplo.** Compra de café pergamino por $20.000.000 a un no obligado a declarar:

1. Base: $20.000.000
2. Tarifa: 3,5%
3. Retención: $20.000.000 × 3,5% = **$700.000**

**Qué cubre el art. 401.** Los pagos o abonos en cuenta **susceptibles de constituir ingreso tributario** para el contribuyente de renta, que hagan las **personas jurídicas y las sociedades de hecho**, por conceptos distintos de los ya enumerados en el inciso 1.

**Ojo:** la tarifa del 3,5% es para **no obligados a declarar**. Para los demás, el artículo remite a las disposiciones de cada concepto.""",
"ET-401", 2026, computos=[20000000, pct(20000000, 3.5)])

add("¿Qué conceptos quedan cubiertos por la retención del art. 401?",
"""Los que **no** estén ya regulados en otra parte, y que sean ingreso tributario del beneficiario.

El art. 401 del ET empieza enumerando las retenciones ya existentes a la fecha de la Ley 50 de 1984:
- ingresos laborales;
- dividendos y participaciones;
- honorarios, comisiones, servicios, arrendamientos;
- rendimientos financieros;
- enajenación de activos fijos;
- loterías, rifas, apuestas y similares;
- patrimonio, pagos al exterior y remesas.

**Después autoriza** al Gobierno para establecer retenciones sobre los **demás** pagos o abonos en cuenta susceptibles de constituir ingreso tributario, hechos por personas jurídicas y sociedades de hecho.

**Es decir:** el art. 401 es una **cláusula residual**, parecida al art. 415 pero con una tarifa propia del 3,5% para no obligados a declarar.

**Ejemplo.** Un pago por un concepto no listado en los arts. 392 a 414, a un beneficiario no obligado a declarar: aplica el 3,5%.

**Ojo:** la diferencia con el art. 415 (15%) está en el sujeto: el 3,5% es para **no obligados a declarar**, y el 15% del art. 415 aplica a los demás casos.""",
"ET-401", 2026, art="ET arts. 401 y 415")

add("Compré un inmueble a una persona jurídica. ¿La retención es requisito para la escritura?",
"""**Sí.** El parágrafo del art. 401 del ET lo establece.

Cuando el comprador de un bien inmueble sea una **persona jurídica o una sociedad de hecho**, la retención en la fuente por renta **constituye un requisito previo** para el otorgamiento de la **escritura pública** o la transferencia de derechos o cuotas representativas de bienes inmuebles.

**El procedimiento:** la persona jurídica paga la retención **mediante recibo oficial de pago** y, posteriormente, **imputa ese pago a la declaración de retención** correspondiente. Así el **notario** o la sociedad administradora de la fiducia o fondo puede **verificar el pago** como requisito previo.

**Ejemplo.** Persona jurídica que compra un local por $500.000.000:

1. Retención del 1% (art. 398): $5.000.000
2. Se paga con recibo oficial **antes** de la escritura
3. El notario verifica el pago
4. Luego se imputa en la declaración de retenciones

**Ojo:** si el comprador es **persona natural**, este parágrafo no aplica; sigue rigiendo el art. 398, con el pago previo ante notario pero sin la exigencia de verificación por recibo oficial.""",
"ET-401", 2026, art="ET arts. 398 y 401", computos=[500000000, pct(500000000, 1)])

add("Vendí un vehículo a una empresa. ¿Quién paga la retención y cuándo?",
"""La **empresa compradora** la practica, y con el art. 401 hay una regla especial cuando es persona jurídica.

**El art. 401 del ET** incluye entre los conceptos con tratamiento propio "la **adquisición de bienes raíces o vehículos**", remitiendo a "las disposiciones que regulan las correspondientes retenciones".

**La norma de fondo es el art. 398:** los ingresos de personas naturales por **enajenación de activos fijos** están sometidos a retención del **1%** del valor de la enajenación, que **debe cancelarse previamente** a la enajenación: ante **notario** si es bien raíz, ante las **oficinas de Tránsito** si es vehículo automotor.

**Ejemplo.** Venta de vehículo por $80.000.000 a una empresa:

1. Retención: 1% = **$800.000**
2. Se cancela **antes** del traspaso, ante el organismo de tránsito
3. La empresa la imputa en su declaración de retenciones

**Ojo:** el parágrafo del art. 401 exige, para **inmuebles** comprados por persona jurídica, el pago con **recibo oficial** y la verificación del notario. Para vehículos, la regla del art. 398 remite a tránsito.""",
"ET-401", 2026, art="ET arts. 398 y 401", computos=[80000000, pct(80000000, 1)])

add("Una naviera extranjera me prestó transporte internacional. ¿Qué retención aplico?",
"""**El 5%.**

El art. 414-1 del ET: los pagos o abonos en cuenta por concepto de **servicios de transporte internacional**, prestados por **empresas de transporte aéreo o marítimo sin domicilio en el país**, están sujetos a retención en la fuente por renta a la tarifa del **cinco por ciento (5%)**.

**Dos condiciones:**
1. que el servicio sea de **transporte internacional**;
2. que la empresa prestadora sea **aérea o marítima** y **sin domicilio en el país**.

**Ejemplo.** Flete internacional de $200.000.000 pagado a una naviera extranjera:

1. Base: $200.000.000
2. Tarifa 5%
3. Retención: **$10.000.000**

**Compare con las tarifas del art. 408:** consultorías y servicios técnicos al exterior van al **20%**, administración o dirección al **33%**. El 5% del art. 414-1 es una tarifa específica y reducida para el transporte internacional.

**Ojo:** si el prestador tiene domicilio en Colombia, no aplica este artículo: rige la tarifa general del concepto.""",
"ET-414-1", 2026, art="ET arts. 408 y 414-1", computos=[200000000, pct(200000000, 5)])

add("¿El transporte internacional de carga y el de pasajeros tienen la misma retención?",
"""El art. 414-1 del ET no distingue: habla de "**servicios de transporte internacional**" en general, prestados por empresas aéreas o marítimas sin domicilio en el país, a la tarifa del **5%**.

**Lo que sí hay que separar es otro tema: el IVA.** Ahí el tratamiento cambia según el servicio:
- el **transporte público o privado nacional e internacional de carga** marítimo, fluvial, terrestre y aéreo está **excluido** de IVA (art. 476, numeral 9);
- el **transporte aéreo nacional de pasajeros** tiene reglas propias de exclusión (numeral 10), y los **tiquetes** están en el 5% del art. 468-3.

**Es decir:** para la **retención en renta** manda el art. 414-1 (5%); para el **IVA** hay que mirar las exclusiones del art. 476.

**Ejemplo.** Flete marítimo internacional de $150.000.000 a una naviera sin domicilio:

1. Retención en renta: 5% = **$7.500.000**
2. IVA: el servicio de carga internacional está excluido (art. 476, numeral 9)

**Ojo:** son dos impuestos con reglas independientes; no se deduce uno del otro.""",
"ET-414-1", 2026, art="ET arts. 414-1, 468-3 y 476", computos=[150000000, pct(150000000, 5)])

add("¿Qué tarifa de retención aplica a los dividendos?",
"""**La del art. 391**, por remisión expresa del art. 407.

El art. 407 del ET es de una sola frase: "En el caso de dividendos y participaciones la tarifa de retención en la fuente será la contemplada en el **artículo 391**".

**Y el art. 391** dispone:
- para los dividendos del **inciso primero del art. 245**: la tarifa señalada en ese artículo, **salvo que se capitalicen** simultáneamente con el pago, caso en el cual **no hay retención**;
- para los arts. **246 y 247**: la retención se efectúa **a las mismas tarifas allí previstas**.

**Y el art. 390** pone el techo: la tarifa que determine el Gobierno **en ningún caso** podrá sobrepasar el **35%**.

**Ejemplo.** Dividendos de $100.000.000: la retención se calcula con la tarifa del art. 391, y en ningún caso podría superar $35.000.000.

**Ojo con el parágrafo del art. 242:** para los dividendos de personas naturales residentes hay además una **tabla** con umbral de 1.090 UVT y tarifa marginal del 15%.

**Conclusión:** el art. 407 no fija tarifa; es un puente entre el régimen de dividendos y el de retención.""",
"ET-407", 2026, art="ET arts. 242, 390, 391 y 407",
computos=[100000000, pct(100000000, 35), 1090])

add("¿Cuánto me retienen por el arrendamiento de un local comercial?",
"""El art. 392 del ET somete a retención los pagos por **arrendamientos** que hagan personas jurídicas y sociedades de hecho.

**Y pone un techo:** respecto de honorarios, comisiones y arrendamientos, el Gobierno determinará los porcentajes **sin que en ningún caso sobrepasen el 20%** del respectivo pago.

**Qué significa.** El Estatuto no trae la tarifa del arrendamiento: la fija el Gobierno, con un límite del 20%. Para el caso concreto hay que buscar la tarifa vigente.

**Ejemplo.** Arriendo de $4.000.000 mensuales:

1. Base: $4.000.000
2. Tarifa: la vigente para arrendamientos (máximo 20%)
3. Si la tarifa aplicable fuera del 3,5%, la retención sería **$140.000**

**Ojo con dos detalles del artículo:**
- el techo del 20% es para **honorarios, comisiones y arrendamientos**;
- para **servicios no profesionales** el techo es del **15%**.

**Y si hay intermediación** (por ejemplo una inmobiliaria), el art. 394 exige certificar el nombre y NIT del **beneficiario** y consignar la retención **a su nombre**.""",
"ET-392", 2026, art="ET arts. 392 y 394",
computos=[4000000, pct(4000000, 3.5)])

add("¿Los honorarios y los servicios tienen la misma retención?",
"""**No.** El art. 392 del ET los separa.

| Concepto | No obligado a declarar | Obligado a declarar |
|---|---|---|
| **Honorarios y comisiones** | **10%** | tarifa que señale el Gobierno |
| **Servicios** | **6%** | tarifa que señale el Gobierno |
| **Servicios no profesionales** | 6% (con techo del 15%) | ídem |
| **Servicios integrales de salud de IPS** | **2%** | 2% |

**Ejemplo.** Dos pagos de $10.000.000 a profesionales no obligados a declarar:

1. Honorarios: 10% = **$1.000.000**
2. Servicios: 6% = **$600.000**
3. Diferencia: $400.000

**Por qué la distinción importa.** La calificación del contrato decide la tarifa. Un contrato de "prestación de servicios profesionales" puede caer en honorarios o en servicios según su naturaleza, y la diferencia es de 4 puntos.

**Y hay una tarifa especial:** los honorarios, comisiones y servicios de las **27 actividades culturales** del art. 392 van al **4%**.

**Ojo:** para los **obligados a declarar** el Estatuto no fija el porcentaje; remite al Gobierno.""",
"ET-392", 2026, art="ET arts. 365 y 392",
computos=[10000000, pct(10000000, 10), pct(10000000, 6)])

add("¿Un contrato de consultoría tiene tarifa especial de retención?",
"""**Sí: 10%**, igual que los honorarios, cuando el beneficiario no está obligado a declarar.

El art. 392 del ET: la tarifa de retención para honorarios y comisiones percibidos por **contribuyentes no obligados a presentar declaración** es del **10%**. Y agrega: "**La misma tarifa se aplicará a los pagos o abonos en cuenta de los contratos de consultoría y a los honorarios en los contratos de administración delegada**".

**Ejemplo.** Consultoría de $25.000.000 a un no obligado a declarar:

1. Base: $25.000.000
2. Tarifa: 10%
3. Retención: **$2.500.000**

**Qué cubre la remisión:**
- **contratos de consultoría**;
- **honorarios en contratos de administración delegada**.

**Y si el consultor está obligado a declarar**, el mismo artículo remite a la tarifa del Gobierno, como en honorarios.

**Ojo con la confusión frecuente.** Consultoría **prestada desde el exterior** no se rige por el art. 392 sino por el art. 408: allí la tarifa es del **20%** para consultorías y servicios técnicos de no residentes. Son supuestos distintos: uno es residente, el otro no.""",
"ET-392", 2026, art="ET arts. 392 y 408", computos=[25000000, pct(25000000, 10)])

add("Le pagué regalías a una empresa extranjera por el uso de una marca. ¿Cuánto retengo?",
"""**El 20%.**

El art. 408 del ET: en los casos de pagos o abonos en cuenta por concepto de intereses, comisiones, honorarios, **regalías**, arrendamientos, compensaciones por servicios personales, o **explotación de toda especie de propiedad industrial o del know-how**, prestación de servicios, beneficios o **regalías provenientes de la propiedad literaria, artística y científica**, explotación de películas cinematográficas y **explotación de software**, la tarifa de retención será del **veinte por ciento (20%) del valor nominal del pago o abono en cuenta**.

**Ejemplo.** Regalías por uso de marca de $120.000.000:

1. Base: valor nominal del pago
2. Tarifa 20%
3. Retención: **$24.000.000**

**Fíjese en la base:** el artículo dice "**valor nominal**", no valor neto ni utilidad.

**Y la lista es amplia:** cubre propiedad industrial, know-how, propiedad literaria, artística y científica, películas y software. Casi cualquier pago por uso de intangible entra por aquí.

**Ojo:** si el pago es por **consultoría o asistencia técnica**, también al 20% (inciso 2 del mismo artículo).""",
"ET-408", 2026, computos=[120000000, pct(120000000, 20)])

add("¿La explotación de software desde el exterior paga retención del 20%?",
"""**Sí**, si el pago es a un no residente y corresponde a explotación.

El art. 408 del ET incluye expresamente la "**explotación de software**" en la lista de conceptos gravados con el **20%** del valor nominal del pago.

**Ejemplo.** Licencia de software pagada a una empresa extranjera por $60.000.000:

1. Base: $60.000.000
2. Tarifa 20%
3. Retención: **$12.000.000**

**Ojo con la calificación.** El artículo habla de "**explotación**": el uso o aprovechamiento del software. No es lo mismo que la compra de una licencia de uso propio sin explotación, que puede tener otro tratamiento.

**Y hay otra regla que se cruza:** el parágrafo 3 del art. 420 del ET dispone que, para IVA, los **intangibles adquiridos o licenciados desde el exterior** se entienden adquiridos **en Colombia** cuando el destinatario tiene aquí su residencia o sede. Es decir: la misma operación puede tener **retención de renta del 20%** y además **IVA**.

**Ojo:** son dos impuestos distintos sobre el mismo pago.""",
"ET-408", 2026, art="ET arts. 408 y 420", computos=[60000000, pct(60000000, 20)])

add("¿Qué pasa si le pago a una empresa de un paraíso fiscal?",
"""Se aplica la **tarifa general de renta para personas jurídicas**, no la tarifa del concepto.

El parágrafo del art. 408 del ET: los pagos o abonos en cuenta por **cualquier concepto** que constituyan **ingreso gravado** para su beneficiario, y este sea **residente o esté constituido, localizado o en funcionamiento en jurisdicciones no cooperantes o de baja o nula imposición** calificadas como tales por el Gobierno colombiano, **o entidades sometidas a un régimen tributario preferencial**, se someterán a retención por renta y ganancia ocasional **a la tarifa general del impuesto sobre la renta y complementarios para personas jurídicas**.

**Qué significa.** No importa si el pago es por servicios, regalías o intereses: si el beneficiario está en una jurisdicción de esa lista, la retención va a la tarifa general de personas jurídicas.

**Ejemplo.** Pago de $100.000.000 por servicios a una entidad en jurisdicción no cooperante: no se aplica el 20% del art. 408, sino la **tarifa general de renta para personas jurídicas**.

**Qué no puedo decirle.** El porcentaje exacto de esa tarifa general, porque el art. 240 **no forma parte de la fuente consultada**.

**Ojo:** la calificación de "jurisdicción no cooperante" la hace el Gobierno; no basta con la intuición.""",
"ET-408", 2026, computos=[100000000])

add("¿Quién es agente de retención en los pagos con tarjeta a plataformas extranjeras?",
"""El **parágrafo 2 del art. 408** del ET designa a varios.

Para la retención del **inciso 8** de ese artículo (venta de bienes o prestación de servicios de no residentes con **presencia económica significativa**, tarifa del **10%**), son agentes de retención:

- las **entidades emisoras de tarjetas de crédito y débito**;
- los **vendedores de tarjetas prepago**;
- los **recaudadores de efectivo a cargo de terceros**;
- las **pasarelas de pago**;
- los **agentes de retención del art. 368** del ET;
- y los demás que **designe la DIAN**.

**Ejemplo.** Suscripción de $12.000.000 a una plataforma extranjera pagada con tarjeta:

1. Retención del 10% (inciso 8 del art. 408): **$1.200.000**
2. La practica la **emisora de la tarjeta** o la **pasarela de pago**, no usted
3. Usted recibe el cobro con la retención ya aplicada

**Ojo:** el artículo también faculta a la DIAN para "regular la forma de aplicación" de la retención. Esa reglamentación **no forma parte de la fuente consultada**.""",
"ET-408", 2026, art="ET arts. 368 y 408", computos=[12000000, pct(12000000, 10)])

add("¿La cláusula del 15% aplica también a los pagos al exterior?",
"""**Sí, pero solo si no hay norma especial.** Y para pagos al exterior casi siempre la hay.

El art. 415 del ET: "en los demás casos", por conceptos **no contemplados en los artículos anteriores** y diferentes a ganancias ocasionales, la tarifa es del **15%** sobre el valor bruto.

**Pero el art. 408 tiene tarifas propias para los pagos al exterior:**
- **20%** consultorías, servicios técnicos, regalías, software;
- **33%** administración o dirección;
- **15%** intereses de créditos de un año o más;
- **10%** presencia económica significativa;
- **5%** intereses de APP con plazo de 8 años o más;
- **1%** leasing de naves y aeronaves, y reaseguros.

**Y el art. 414-1:** **5%** para transporte internacional de empresas aéreas o marítimas sin domicilio.

**Ejemplo.** Pago de $50.000.000 al exterior por regalías:

1. No se aplica el 15% del art. 415
2. Aplica el **20%** del art. 408
3. Retención: **$10.000.000**

**Ojo:** el 15% del art. 415 es **residual**. Antes de aplicarlo hay que descartar el art. 408, el art. 414-1 y el art. 412.

**Y para no obligados a declarar** existe otra cláusula: el **3,5%** del art. 401.""",
"ET-415", 2026, art="ET arts. 401, 408, 412, 414-1 y 415",
computos=[50000000, pct(50000000, 20)])
add("¿Por qué hay dos tarifas de cierre: 3,5% y 15%?",
"""Porque dependen de si el beneficiario **está o no obligado a declarar**.

**Art. 401:** para los pagos residuales percibidos por **contribuyentes no obligados a presentar declaración de renta**, la tarifa es del **3,5%**.

**Art. 415:** "en los demás casos", por conceptos no contemplados en los artículos anteriores y diferentes a ganancias ocasionales, la tarifa es del **15%**.

**La lógica.** Quien no declara no tiene dónde imputar la retención como saldo a favor, así que se le retiene menos. Quien declara sí la imputa (art. 373), y por eso soporta una tarifa mayor.

**Ejemplo comparativo** con un pago de $50.000.000 por un concepto residual:

| Beneficiario | Tarifa | Retención |
|---|---|---|
| No obligado a declarar | 3,5% | **$1.750.000** |
| Obligado a declarar | 15% | **$7.500.000** |

**Ojo:** hay que acreditar la condición de no obligado. Si el beneficiario declara, aplica el 15%.

**Y cuidado:** ambos artículos son residuales. Si el concepto tiene artículo propio (honorarios, servicios, arrendamientos, dividendos…), ese manda.""",
"ET-415", 2026, art="ET arts. 373, 401 y 415",
computos=[50000000, pct(50000000, 3.5), pct(50000000, 15)])

add("Contrato de obra con un ingeniero colombiano. ¿Qué retención aplica?",
"""La de los **residentes**, según el art. 412 del ET.

Ese artículo, para los contratos **"llave en mano"** y demás de **confección de obra material**:
1. considera renta de fuente nacional para el contratista **el valor total del contrato**;
2. obliga al contratante a retener sobre el **valor bruto de la totalidad de los pagos**;
3. fija **1%** para contratistas **extranjeros** sin domicilio, personas naturales sin residencia o sucesiones ilíquidas de extranjeros no residentes;
4. y para "**los demás contratistas**", dispone que la tarifa "será la misma aplicable a los **colombianos residentes o domiciliados** en el país, **según las normas vigentes en el momento del respectivo pago**".

**Qué significa para su caso.** Un ingeniero colombiano residente entra en el numeral 4: se le aplica la tarifa vigente para residentes, que **el artículo no fija**.

**Ejemplo.** Contrato de obra por $400.000.000:

- contratista extranjero sin domicilio → **$4.000.000** (1%)
- contratista colombiano → la tarifa vigente, que hay que consultar en la reglamentación

**Ojo:** la base es el **valor total del contrato**, no el AIU ni la utilidad.""",
"ET-412", 2026, art="ET arts. 412 y 413", computos=[400000000, pct(400000000, 1)])

add("¿La retención de llave en mano se calcula sobre el AIU o sobre el valor total?",
"""Sobre el **valor total del contrato**, no sobre el AIU.

El art. 412 del ET: en los contratos "llave en mano" y demás de **confección de obra material**, se considera **renta de fuente nacional para el contratista el valor total del respectivo contrato**. Y el contratante efectúa retención "sobre el **valor bruto de la totalidad de los pagos o abonos en cuenta** que haga en desarrollo del contrato".

**Fíjese en las dos expresiones:** "valor total del contrato" y "valor bruto de la totalidad de los pagos". Ninguna menciona el AIU.

**Ejemplo.** Contrato llave en mano por $600.000.000 con contratista extranjero sin domicilio:

1. Base: valor bruto de los pagos = $600.000.000
2. Tarifa: 1%
3. Retención: **$6.000.000**

**Contraste con otros casos.** El AIU sí es base en:
- **IVA** de vigilancia, aseo y temporales (art. 462-1), con piso del 10% del contrato;
- **IVA** del numeral 4 del art. 468-3, que usa "la parte correspondiente al AIU".

**Ojo:** no traslade la lógica del AIU del IVA a la retención de renta del art. 412. Son normas distintas.""",
"ET-412", 2026, art="ET arts. 412, 462-1 y 468-3",
computos=[600000000, pct(600000000, 1)])
add("¿Los profesores extranjeros tienen tarifa especial de retención?",
"""**Sí: 7%**, con tres condiciones.

El art. 409 del ET: en el caso de **profesores extranjeros sin residencia en el país**, contratados por **períodos no superiores a cuatro (4) meses** por **instituciones de educación superior aprobadas por el ICFES**, únicamente se causará impuesto sobre la renta a la tarifa del **siete por ciento (7%)**. Ese impuesto **será retenido en la fuente en el momento del pago o abono en cuenta**.

**Las tres condiciones:**
1. profesor **extranjero sin residencia**;
2. contrato de **máximo 4 meses**;
3. institución de educación superior **aprobada por el ICFES**.

**Ejemplo.** Honorarios de $18.000.000 por un curso de dos meses:

1. Base: $18.000.000
2. Tarifa 7%
3. Retención: **$1.260.000**

**Compare:** si el mismo profesor fuera contratado por 6 meses, no aplicaría el 7% y habría que ir a las tarifas generales de servicios (art. 392) o de pagos al exterior (art. 408, 20% para servicios técnicos).

**Ojo:** el artículo dice "únicamente se causará impuesto a la tarifa del 7%", lo que sugiere un tratamiento especial del ingreso, no solo de la retención.""",
"ET-409", 2026, art="ET arts. 392, 408 y 409", computos=[18000000, pct(18000000, 7)])

add("Compré mi apartamento en 1990. ¿Puedo aplicar la reducción del art. 399?",
f"""**No.** La reducción solo aplica a inmuebles adquiridos **antes del 1 de enero de 1987**.

El art. 399 del ET condiciona el beneficio a que la casa o apartamento de habitación se haya adquirido **con anterioridad al 1 de enero de 1987**. La tabla de porcentajes arranca en 1986 (10%) y sigue hacia atrás.

**Su caso.** Adquirido en 1990: no hay reducción. Se aplica el **1% completo** del art. 398.

**Ejemplo.** Venta por $280.000.000:

1. Retención del art. 398: $280.000.000 × 1% = **${money(pct(280000000, 1))}**
2. Reducción del art. 399: **no aplica**
3. Retención final: **${money(pct(280000000, 1))}**

**Y la tabla, para contraste:**

| Año de adquisición | Reducción |
|---|---|
| 1986 | 10% |
| 1985 | 20% |
| 1984 | 30% |
| 1983 | 40% |

**Ojo con el alcance.** La reducción del art. 399 no es una tabla progresiva hacia el futuro: es un beneficio que se agota en 1986 y se cierra con la fecha de corte del 1 de enero de 1987.

**Y con la base.** La reducción se aplica sobre el **porcentaje de retención**, no sobre el valor del inmueble. El resultado es el mismo, pero el orden ayuda a no equivocarse.""",
"ET-399", 2026, art="ET arts. 398 y 399", computos=[280000000, pct(280000000, 1)])

add("¿La hipoteca de una vivienda de interés social también queda libre de retención?",
f"""**Sí.** El art. 400 del ET cubre la compraventa **y la hipoteca**.

El texto exceptúa del pago de retenciones el otorgamiento, la autorización y el registro de cualquier escritura pública de **compraventa o de hipoteca** de una vivienda de interés social de que trata la Ley 9 de 1989.

**Fíjese en el "o".** La norma no habla solo de la escritura de venta: incluye la de **hipoteca**. Una VIS financiada con crédito hipotecario no exige retención ni en la escritura de compraventa ni en la de hipoteca.

**Ejemplo.** Compra de VIS por $180.000.000 con crédito hipotecario:

1. Escritura de compraventa: **sin retención**
2. Escritura de hipoteca: **sin retención**
3. En una vivienda no VIS, la retención del 1% sería ${money(pct(180000000, 1))} y se pagaría antes de la escritura

**Qué cubre el artículo, en detalle:**
- la **compraventa**;
- la **hipoteca**;
- los actos de **otorgamiento, autorización y registro**.

**Ojo con el alcance.** La excepción es para **vivienda de interés social** en los términos de la Ley 9 de 1989. No cubre cualquier vivienda, ni cualquier inmueble.

**Y con el art. 401:** ese artículo exige, para inmuebles comprados por personas jurídicas, el pago con recibo oficial como requisito de la escritura. En VIS, el art. 400 exceptúa esa exigencia.""",
"ET-400", 2026, art="ET arts. 398, 400 y 401", computos=[180000000, pct(180000000, 1)])

add("¿Cuál es la tarifa de retención para títulos de deuda pública a largo plazo?",
"""**4%**, si el plazo de redención es de al menos **cinco años**.

El art. 397-1 del ET: la tarifa de retención aplicable a los **rendimientos financieros** provenientes de:
- **títulos emitidos por entidades vigiladas por la Superintendencia Bancaria**, o
- **títulos emitidos en desarrollo de operaciones de deuda pública**,

cuyo **período de redención no sea inferior a cinco (5) años**, será del **cuatro por ciento (4%)**.

**Ejemplo.** Rendimientos de $20.000.000 en un título de deuda pública a 6 años:

1. Base: $20.000.000
2. Tarifa 4%
3. Retención: **$800.000**

**Compare con la regla general:** los rendimientos financieros del art. 395 se rigen por la tarifa que fije el Gobierno. El 4% del art. 397-1 es una tarifa **legal y reducida**, que premia el plazo largo.

**Ojo:** si el título redime en **menos de 5 años**, no aplica el 4% y hay que ir a la tarifa general del concepto.""",
"ET-397-1", 2026, art="ET arts. 395 y 397-1", computos=[20000000, pct(20000000, 4)])

add("Un título con descuento se redime por encima del nominal. ¿Sobre qué se retiene?",
"""Sobre el **exceso**, además de las diferencias que prevé el art. 397.

El art. 397 del ET: en los títulos con descuento, el rendimiento y la retención se causan **en la enajenación**, sobre:
- la diferencia entre **valor nominal** y **valor de colocación**, o
- la diferencia entre **valor de adquisición** y **valor de enajenación**, cuando este último fuere inferior al de adquisición.

**Y agrega:** "En el evento de que el título sea **redimible por un valor superior al nominal**, este **exceso**" también se considera, en los términos del artículo.

**Ejemplo.** Título con nominal de $20.000.000:

1. Colocado en $19.000.000 (descuento de $1.000.000)
2. Redimible por $21.000.000
3. Exceso sobre el nominal: **$2.000.000**
4. Sobre ese exceso se calcula la retención correspondiente

**Ojo:** hay dos bases posibles según el caso (nominal contra colocación, o adquisición contra enajenación). El artículo no las suma: se aplica la que corresponda a la operación.

**Y el art. 397-1** tiene una tarifa especial del **4%** para títulos de deuda pública o de entidades vigiladas con redención de **5 años o más**.""",
"ET-397", 2026, art="ET arts. 397 y 397-1",
computos=[20000000, 19000000, 21000000, 2000000])
add("¿La retención por arrendamiento se consigna a nombre de quién?",
"""**A nombre del beneficiario**, es decir, del arrendador.

El art. 394 del ET: en el caso de arrendamientos, cuando existe **intermediación**, quien recibe el pago deberá **expedir a quien lo efectuó un certificado** en donde conste el **nombre y NIT del respectivo beneficiario**, y en tal evento **la consignación de la suma retenida se hará a nombre del beneficiario**.

**Ejemplo.** Arriendo de $5.000.000 pagado a través de una inmobiliaria:

1. El inquilino retiene sobre el pago (art. 392)
2. La inmobiliaria certifica el **nombre y NIT del arrendador**
3. La consignación va **a nombre del arrendador**
4. El arrendador la imputa en su declaración (art. 373)

**Por qué importa.** Si la retención se consigna a nombre de la inmobiliaria, el arrendador no puede acreditarla: no aparece asociada a su NIT.

**Ojo:** el certificado debe identificar al **beneficiario**, no al intermediario. Es el error más común en arriendos administrados.""",
"ET-394", 2026, art="ET arts. 373 y 394", computos=[5000000])

add("¿Quién practica la retención en las comisiones bursátiles?",
"""**La respectiva Bolsa.**

El art. 393 del ET: en el caso de comisiones por concepto de **transacciones realizadas en Bolsa**, la retención en la fuente **se efectúa por la respectiva Bolsa**, y **se extiende a los pagos que por concepto de comisiones se reciban de personas naturales**.

Y agrega que a la Bolsa **le son aplicables las disposiciones que regulan la retención en la fuente**.

**Ejemplo.** Comisión de $3.000.000 por una operación de bolsa:

1. La Bolsa practica la retención que corresponda
2. Expide el certificado (art. 381)
3. El comisionista la imputa en su declaración

**Dos precisiones:**
- la retención la hace la **Bolsa**, no el comitente ni el comisionista;
- se extiende a pagos **de personas naturales**, aunque estas no sean agentes de retención por regla general.

**Ojo:** el art. 368 define a los agentes por su **intervención** en la operación; la Bolsa encaja por esa vía, y el art. 393 precisa el caso.""",
"ET-393", 2026, art="ET arts. 368, 381 y 393", computos=[3000000])

add("¿Qué tarifa de retención tiene un premio de lotería?",
"""**10%** sobre el valor bruto, si supera **48 UVT**.

**La tarifa.** El art. 415 del ET, inciso 2: en el caso de las **ganancias ocasionales**, la retención será del **diez por ciento (10%)** sobre el valor bruto del pago o abono en cuenta.

**El umbral.** El art. 404-1: la retención sobre pagos por **loterías, rifas, apuestas y similares** se efectúa cuando el valor del pago **sea superior a 48 UVT**. En 2026, """ + conv(48) + """

**El momento.** El art. 402: en el **momento del pago**, por la persona natural o jurídica encargada de pagar.

**Ejemplo.** Premio de $20.000.000:

1. Supera el umbral de $2.514.000
2. Retención: 10% de $20.000.000 = **$2.000.000**
3. Neto: $18.000.000

**Ojo con el parágrafo del art. 415:** la retención del 10% sobre ganancias ocasionales **no aplica a los inversionistas de portafolio**, para quienes rige la tarifa del art. 18-1.

**Y para premios en especie:** el art. 403 permite pagar la retención dentro de los **seis meses** siguientes, con garantía.""",
"ET-415", 2026, art="ET arts. 402, 403, 404-1 y 415",
computos=[uvt(48, 2026), 20000000, pct(20000000, 10)])

add("¿Cuándo no hay retención por un pago al exterior?",
"""Cuando el pago **no corresponde a renta o ganancia ocasional de fuente nacional**.

El art. 418 del ET: no habrá retención sobre los pagos o abonos en cuenta que no correspondan a rentas o ganancias ocasionales de fuente nacional, **hecho que deberá demostrarse** cuando la Dirección General de Impuestos Nacionales lo exija.

**La carga de la prueba es del pagador.** No basta afirmar que el pago no es de fuente nacional: hay que poder demostrarlo.

**Cómo se relaciona con el art. 406.** Ese artículo obliga a retener a quienes paguen rentas **sujetas a impuesto en Colombia** a favor de:
1. sociedades u otras entidades extranjeras sin domicilio en el país;
2. personas naturales extranjeras sin residencia;
3. sucesiones ilíquidas de extranjeros que no eran residentes.

Si la renta no es de fuente nacional, no hay sujeción y, por tanto, no hay retención.

**Ejemplo.** Pago a una empresa extranjera por un servicio prestado y aprovechado íntegramente fuera del país, sin vínculo con rentas de fuente nacional: no se retiene, pero debe conservarse la prueba.

**Ojo:** hay además exclusiones específicas, como la del art. 416 (deuda externa de la Nación).""",
"ET-418", 2026, art="ET arts. 406, 416 y 418")

add("¿Qué debo conservar cuando hago un pago al exterior con retención?",
"""El **comprobante de consignación** de lo retenido.

El art. 419 del ET: sin perjuicio de los requisitos para la aceptación de gastos en el exterior con relación de causalidad con rentas de fuente dentro del país, el contribuyente debe:
1. **conservar el comprobante de consignación de lo retenido** a título de renta, **si lo pagado constituye para su beneficiario ingreso gravable en Colombia**;
2. **cumplir las regulaciones del régimen cambiario** vigente.

**Ejemplo.** Consultoría pagada a una sociedad extranjera con retención del 20% (art. 408) por $100.000.000:

1. Retención: $20.000.000
2. Debe conservar el **comprobante de consignación** de esos $20.000.000
3. Sin ese comprobante, la deducción del gasto puede cuestionarse

**Cuándo no aplica la exigencia del comprobante.** Cuando el pago **no es ingreso gravable en Colombia** (art. 418). Pero las reglas cambiarias siguen aplicando.

**Ojo:** conservar el comprobante no es un trámite: es el soporte de la deducción. Sin él, el gasto en el exterior queda expuesto.""",
"ET-419", 2026, art="ET arts. 408, 418 y 419", computos=[100000000, pct(100000000, 20)])

add("¿Los intereses de deuda externa que paga el Gobierno tienen retención?",
"""**No.** El art. 416 del ET: el pago por la **Nación y demás entidades de derecho público** del **principal, intereses, comisiones y demás gastos** correspondientes a **empréstitos y títulos de deuda externa** **no está sujeto a retención en la fuente**.

**Qué cubre.** No solo intereses: también principal, comisiones y demás gastos.

**Quién queda cubierto.** La **Nación y las demás entidades de derecho público**. No es una exención general.

**Contraste con el art. 408:** ese artículo sí grava con **15%** los rendimientos financieros pagados a no residentes en créditos de un año o más. La diferencia está en el **sujeto pagador** y en el tipo de operación.

**Ejemplo.** Si una empresa privada paga intereses a un acreedor del exterior: art. 408, 15%. Si paga la Nación por su deuda externa: art. 416, sin retención.

**Ojo:** la exclusión es del art. 416 y aplica a **deuda externa** de entidades públicas. Un pago de una entidad pública por otro concepto no queda cubierto.""",
"ET-416", 2026, art="ET arts. 408 y 416", computos=[pct(100000000, 15), 100000000])

add("¿Cuál es el techo de la retención sobre dividendos?",
"""El **35%**.

El art. 390 del ET: la tarifa aplicable a los dividendos y participaciones contemplados en el **art. 49** será la que **determine el Gobierno Nacional**, y **en ningún caso** la tarifa podrá sobrepasar el **treinta y cinco por ciento (35%)**.

**Qué significa.** El artículo no fija la tarifa: fija el **límite** y remite al Gobierno.

**Ejemplo.** Dividendo de $200.000.000:

1. Retención máxima posible: 35% = **$70.000.000**
2. La tarifa aplicable puede ser menor

**Cómo se conecta con el art. 407.** Ese artículo remite la tarifa de retención de dividendos al **art. 391**, que a su vez distingue según el artículo de origen (arts. 245, 246 y 247).

**Y con el parágrafo del art. 242:** para personas naturales residentes hay una tabla con umbral de **1.090 UVT** y tarifa marginal del **15%** sobre el exceso.

**Ojo:** el 35% es un **techo**, no una tarifa por defecto. Una respuesta que diga "a los dividendos se les retiene el 35%" está confundiendo el límite con la tarifa.""",
"ET-390", 2026, art="ET arts. 242, 390, 391 y 407",
computos=[200000000, pct(200000000, 35), 1090, 245, 246, 247])

add("Si capitalizo el dividendo en la sociedad, ¿me retienen?",
"""**No**, si la capitalización es simultánea con el pago.

El art. 391 del ET: la tarifa de retención para los dividendos y participaciones del **inciso primero del art. 245** es la señalada en ese artículo, **salvo que se capitalicen en la sociedad simultáneamente con el pago o abono en cuenta, en cuyo caso no habrá retención**.

**La palabra clave es "simultáneamente".** Si el dividendo se decreta y paga, y **después** el socio decide capitalizar, la retención ya se causó.

**Ejemplo.**

| Situación | ¿Retención? |
|---|---|
| Asamblea decreta dividendo y en el mismo acto lo capitaliza | **No** |
| Dividendo pagado en marzo, capitalizado en agosto | **Sí**, en marzo |

**Y para los arts. 246 y 247**, el mismo artículo dispone que la retención se efectúa **a las mismas tarifas allí previstas**.

**Ojo:** la capitalización no es una forma de "evitar" la retención; es un supuesto que la ley excluye cuando ocurre en el mismo momento del pago.""",
"ET-391", 2026, art="ET arts. 245, 246, 247 y 391")

add("¿A quién se le practica retención por dividendos?",
"""El art. 389 del ET enumera los supuestos.

Están sometidos a retención:
1. los dividendos y participaciones percibidos por **sociedades u otras entidades extranjeras**;
2. los percibidos por **personas naturales extranjeras sin residencia** en Colombia;
3. los percibidos por **sucesiones ilíquidas de causantes extranjeros** que no eran residentes;
4. igualmente, los dividendos y participaciones que perciban **socios, accionistas, asociados y suscriptores** en los casos que el artículo señala.

**Qué implica.** No todos los dividendos tienen el mismo tratamiento: depende de **quién los recibe** y de si provienen de utilidades gravadas o no gravadas.

**Ejemplo.** Una sociedad extranjera que recibe dividendos de una sociedad colombiana: queda cubierta por el numeral 1 y se le practica retención.

**Conexión con el art. 242:** para personas naturales residentes, la tarifa depende de la subcédula, y el parágrafo fija la tabla con umbral de 1.090 UVT para 2026.

**Ojo:** este artículo dice **a quién** se retiene; la tarifa está en los arts. 390, 391 y 407.""",
"ET-389", 2026, art="ET arts. 242, 389, 390, 391 y 407", computos=[1090])

add("¿Sobre qué se calcula la retención de rendimientos financieros?",
"""Sobre el **valor bruto** del rendimiento.

El art. 396 del ET: para efectos de la retención en la fuente, los porcentajes que fije el Gobierno **podrán aplicarse sobre el valor bruto del pago o abono en cuenta** correspondiente al respectivo rendimiento.

**Ejemplo.** Rendimiento de $4.000.000 con tarifa del 7%:

1. Base bruta: $4.000.000
2. Retención: **$280.000**
3. No se descuentan primero comisiones ni gastos

**Qué es rendimiento financiero (art. 395):** intereses, descuentos, beneficios, ganancias, utilidades y, en general, lo correspondiente a **rendimientos de capital** o a diferencias entre valor presente y valor futuro, **cualesquiera sean las condiciones o denominaciones**.

**Ojo:** la amplitud del art. 395 es deliberada. Si el pago es económicamente un rendimiento de capital, cae, sin importar cómo se llame en el contrato.

**Y el art. 397-1** tiene una tarifa especial del **4%** para títulos de entidades vigiladas o de deuda pública con redención de **5 años o más**.""",
"ET-396", 2026, art="ET arts. 395, 396 y 397-1",
computos=[4000000, pct(4000000, 7)])

add("¿Hay retención sobre los rendimientos que paga una persona natural?",
"""**La regla del art. 395 habla de personas jurídicas y sociedades de hecho.**

El texto: "Establécese una retención en la fuente sobre los pagos o abonos en cuenta que efectúen **las personas jurídicas y sociedades de hecho**, por concepto de rendimientos financieros..."

**Es decir:** la norma que crea la retención sobre rendimientos financieros está dirigida a esos sujetos. Una persona natural **no comerciante** no queda cubierta por ese artículo.

**Pero atención:** el art. 368-2 extiende la calidad de agente a las **personas naturales comerciantes** que en el año anterior superaron **30.000 UVT** de patrimonio o ingresos, y lo hace "sobre los conceptos a los cuales se refieren los **artículos 392, 395 y 401**". Es decir, sí incluye los rendimientos financieros del art. 395.

**Ejemplo.** Comerciante persona natural con ingresos de $2.000.000.000 el año anterior que paga intereses a un tercero:

1. Supera el umbral de 30.000 UVT (""" + conv(30000) + """ en 2026)
2. Debe practicar retención por el concepto del art. 395
3. A la tarifa vigente para rendimientos financieros

**Ojo:** sin la calidad de comerciante con ese umbral, la persona natural no es agente por este concepto.""",
"ET-395", 2026, art="ET arts. 368-2 y 395", computos=[uvt(30000, 2026), 2000000000])

add("¿La retención de activos fijos aplica a cualquier bien?",
"""El art. 398 del ET habla de **activos fijos** en general, con una tarifa del **1%**.

El texto: "Los ingresos que obtengan las **personas naturales** por concepto de la **enajenación de activos fijos**, estarán sometidos a una retención en la fuente equivalente al **uno por ciento (1%) del valor de la enajenación**."

**No distingue por tipo de bien.** Y el mismo artículo fija dónde se paga:
- **notario**, para bienes raíces;
- **oficinas de Tránsito**, para vehículos automotores;
- **entidades autorizadas** para recaudar impuestos, en los demás casos.

**Ejemplo.** Venta de maquinaria por $60.000.000:

1. Retención: 1% = **$600.000**
2. Se paga en la entidad autorizada para recaudar (no hay notario ni tránsito)
3. Se cancela **previamente** a la enajenación

**Excepciones y ajustes que conviene tener presentes:**
- art. 399: reducción para casa o apartamento de habitación adquirido antes de 1987;
- art. 400: VIS, sin exigencia de retención para la escritura;
- art. 401, parágrafo: para inmuebles comprados por persona jurídica, recibo oficial como requisito.

**Ojo:** la retención es del **1% del valor de la enajenación**, no de la utilidad.""",
"ET-398", 2026, art="ET arts. 398, 399, 400 y 401",
computos=[60000000, pct(60000000, 1)])

add("¿Qué retención aplica a la venta de chatarra?",
"""La siderúrgica retiene el **100% del IVA**, no un porcentaje de renta.

El art. 437-4 del ET (tema de IVA): el IVA causado en la venta de **chatarra** de las partidas **72.04, 74.04 y 76.02** se genera cuando es vendida a las **siderúrgicas**, y ese IVA **es retenido en el 100% por la siderúrgica**.

**Ejemplo.** Venta de chatarra por $30.000.000:

1. IVA al 19% (art. 468, 2026): $5.700.000
2. Retención del 100% del IVA: **$5.700.000**
3. El vendedor recibe $30.000.000 y nada de IVA

**Qué pasa con la retención de renta.** Es un tema aparte: si el vendedor es persona natural, la venta de un activo fijo puede estar sujeta al **1%** del art. 398.

**Ejemplo completo.** Vendedor persona natural:

1. Renta: 1% de $30.000.000 = **$300.000**
2. IVA retenido: **$5.700.000**
3. Total retenido: $6.000.000

**Ojo:** no confundir las dos retenciones. Una es de renta (1%) y la otra de IVA (100% del impuesto). Se declaran en formularios distintos.""",
"ET-437-4", 2026, art="ET arts. 398, 437-4 y 468",
computos=[30000000, pct(30000000, 19), pct(30000000, 1)])

add("¿Qué pasa si le pago a un proveedor que no me da factura?",
"""El pago sigue sujeto a retención, y además hay consecuencias por la falta de factura.

**La retención.** El art. 401 del ET grava los pagos "susceptibles de constituir ingreso tributario" para el beneficiario, sin condicionar la retención a que exista factura. La obligación nace del **pago**, no del documento.

**Y el art. 453** (tema de IVA) advierte la consecuencia: cuando se establece la **inexistencia de factura**, se considera como valor de la operación el **corriente en plaza**, salvo prueba en contrario.

**Ejemplo.** Pago de $10.000.000 a un proveedor sin factura:

1. Retención: se practica igual, según el concepto (por ejemplo 3,5% del art. 401 si es no obligado a declarar)
2. En IVA: la base puede recalcularse a valor de mercado (art. 453)
3. En renta: el gasto puede rechazarse por falta de soporte (art. 334)

**Ojo:** no facturar no libera de retener. Y la falta de soporte expone el gasto en renta y la base en IVA.

**Recomendación:** exija factura electrónica antes de pagar; es el soporte de la retención, del gasto y del IVA descontable.""",
"ET-401", 2026, art="ET arts. 334, 401 y 453", computos=[10000000, pct(10000000, 3.5)])

add("¿Cuánto me retienen por un contrato de administración delegada?",
"""El **10%**, si el beneficiario no está obligado a declarar.

El art. 392 del ET: la tarifa de retención para honorarios y comisiones percibidos por **contribuyentes no obligados a presentar declaración** es del **10%**. Y precisa: "La misma tarifa se aplicará a los pagos o abonos en cuenta de los contratos de **consultoría** y a los **honorarios en los contratos de administración delegada**".

**Ejemplo.** Honorarios de administración delegada por $15.000.000 a un no obligado a declarar:

1. Base: $15.000.000
2. Tarifa 10%
3. Retención: **$1.500.000**

**Qué distingue la administración delegada.** No es un contrato de servicios cualquiera: el artículo la menciona expresamente junto con la consultoría, y les da la tarifa de honorarios.

**Ojo:** si el beneficiario **sí** está obligado a declarar, el mismo artículo remite a la tarifa del Gobierno, como en honorarios.

**Y el techo general:** para honorarios, comisiones y arrendamientos, los porcentajes no pueden superar el **20%**; para servicios no profesionales, el **15%**.""",
"ET-392", 2026, art="ET arts. 365 y 392",
computos=[15000000, pct(15000000, 10)])

add("¿Los servicios de vigilancia tienen tarifa especial de retención?",
"""Para **retención en renta**, el art. 392 del ET no les da una tarifa propia: caen en "servicios".

Para **IVA**, sí hay una tarifa especial: el numeral 4 del art. 468-3 grava los servicios de **vigilancia, supervisión, conserjería, aseo y temporales de empleo** con el **5%**, cuando los presta una entidad en las condiciones que allí se exigen (personas con discapacidad certificada, objeto social exclusivo, vigiladas por la Superintendencia de Economía Solidaria).

**Y la base del IVA es especial:** el **AIU**, que no puede ser inferior al **10% del valor del contrato** (art. 462-1).

**Ejemplo.** Contrato de vigilancia por $200.000.000:

1. **Renta:** retención por el concepto de servicios, a la tarifa vigente (art. 392)
2. **IVA:** base = AIU del 10% = $20.000.000; tarifa 5% → **$1.000.000**

**Ojo:** son dos impuestos con bases distintas. En renta se retiene sobre el pago; en IVA se liquida sobre el AIU.

**Y si la entidad no cumple las condiciones del numeral 4**, el servicio de vigilancia va al **19%** general del art. 468.""",
"ET-392", 2026, art="ET arts. 392, 462-1 y 468-3",
computos=[200000000, pct(200000000, 10), pct(20000000, 5)])

add("¿Qué retención aplica a un pago por servicios técnicos desde el exterior?",
"""**El 20%.**

El art. 408 del ET, inciso 2: los pagos o abonos en cuenta por concepto de **consultorías, servicios técnicos y de asistencia técnica**, prestados por **personas no residentes o no domiciliadas en Colombia**, están sujetos a retención a la **tarifa única del 20%**, a título de renta, **bien sea que se presten en el país o desde el exterior**.

**Ejemplo.** Servicio técnico de $80.000.000 pagado a una empresa extranjera:

1. Base: $80.000.000
2. Tarifa 20%
3. Retención: **$16.000.000**

**Dos precisiones del texto:**
1. la tarifa es **única**: no depende de dónde se preste el servicio;
2. es **a título de renta** (no de IVA).

**Y el art. 406** confirma el deber de retener: quienes paguen rentas sujetas a impuesto en Colombia a favor de sociedades extranjeras sin domicilio (numeral 1).

**Ojo:** si el servicio es de **transporte internacional**, aplica la tarifa especial del **5%** del art. 414-1, no el 20%.""",
"ET-408", 2026, art="ET arts. 406, 408 y 414-1",
computos=[80000000, pct(80000000, 20)])

add("¿Hay retención sobre las comisiones que pago a un vendedor independiente?",
"""**Sí.** El art. 392 del ET incluye las **comisiones** entre los conceptos sujetos a retención.

**La tarifa depende de si el beneficiario declara:**
- **no obligado a declarar**: **10%**;
- **obligado a declarar**: la que señale el Gobierno.

**Y el techo:** para honorarios, comisiones y arrendamientos, los porcentajes **no pueden superar el 20%**.

**Ejemplo.** Comisiones de $12.000.000 a un vendedor no obligado a declarar:

1. Base: $12.000.000
2. Tarifa 10%
3. Retención: **$1.200.000**
4. Neto: $10.800.000

**Ojo con la calificación.** Una comisión puede ser:
- **comisión mercantil** (por vender por cuenta de otro) → art. 392;
- **comisión bursátil** → art. 393, la retiene la Bolsa.

**Y si es comisión por servicios del sector cultural**, el art. 392 le da la tarifa del **4%** cuando la actividad está en la lista de las 27 actividades del DANE.

**Recomendación:** documente la naturaleza del pago; de ella depende la tarifa.""",
"ET-392", 2026, art="ET arts. 392 y 393", computos=[12000000, pct(12000000, 10)])

add("¿Cuál es el límite de la retención que puede fijar el Gobierno para honorarios?",
"""El **20%** del respectivo pago.

El art. 392 del ET: respecto de los conceptos de **honorarios, comisiones y arrendamientos**, el Gobierno determinará mediante decreto los porcentajes de retención, "**sin que en ningún caso sobrepasen el 20% del respectivo pago**".

**Y para servicios no profesionales:** "la tarifa **no podrá sobrepasar el 15%** del respectivo pago o abono en cuenta".

**Ejemplo.** Honorarios de $50.000.000: la retención máxima posible sería $10.000.000 (20%). La tarifa aplicable puede ser menor.

**Otros techos del mismo artículo:**
- **no obligados a declarar**: 10% en honorarios y comisiones, 6% en servicios (tarifas fijas, no techos);
- **IPS con servicios integrales de salud**: 2%;
- **actividades culturales**: 4%.

**Ojo:** el 20% es un **techo de la facultad reglamentaria**, no una tarifa aplicable por defecto. Confundirlos lleva a retener de más.

**Y hay otro techo en el art. 366:** las retenciones nuevas que cree el Gobierno no pueden exceder el **3%**.""",
"ET-392", 2026, art="ET arts. 366 y 392", computos=[50000000, pct(50000000, 20)])

add("¿Qué diferencia hay entre el art. 366 y el art. 392 en materia de topes?",
"""Son **techos distintos para supuestos distintos**.

**Art. 366:** cuando el Gobierno crea **retenciones nuevas**, los porcentajes **no podrán exceder del 3%** del respectivo pago o abono en cuenta.

**Art. 392:** para **honorarios, comisiones y arrendamientos**, los porcentajes que fije el Gobierno **no pueden superar el 20%**; para **servicios no profesionales**, el **15%**.

**Ejemplo comparativo.** Un pago de $10.000.000:

| Supuesto | Techo | Retención máxima |
|---|---|---|
| Retención nueva (art. 366) | 3% | **$300.000** |
| Honorarios (art. 392) | 20% | **$2.000.000** |
| Servicios no profesionales (art. 392) | 15% | **$1.500.000** |

**Por qué importa.** El 3% del art. 366 es una **restricción a la facultad de crear retenciones**, no una tarifa general. Aplicarlo a honorarios sería un error: ahí rige el 20% del art. 392.

**Ojo:** el art. 366 se refiere a retenciones **nuevas**, distintas de las vigentes al 27 de diciembre de 1984.""",
"ET-366", 2026, art="ET arts. 366 y 392",
computos=[10000000, pct(10000000, 3), pct(10000000, 20), pct(10000000, 15)])

add("¿Cuál es el techo de la retención sobre ingresos del exterior?",
"""El **30%**.

El art. 366-1 del ET: el Gobierno Nacional podrá señalar porcentajes de retención **no superiores al treinta por ciento (30%)** del respectivo pago o abono en cuenta, cuando se trate de **ingresos constitutivos de renta o ganancia ocasional provenientes del exterior en moneda extranjera**, independientemente de la clase de beneficiario.

**Ejemplo.** Ingreso del exterior de $200.000.000: la retención máxima que podría fijarse sería $60.000.000 (30%).

**Cómo se relaciona con las tarifas concretas.** El art. 408 tiene tarifas específicas para pagos al exterior:
- **20%** consultorías y servicios técnicos;
- **33%** administración o dirección;
- **15%** intereses de créditos de un año o más;
- **10%** presencia económica significativa;
- **1%** leasing de naves y aeronaves, y reaseguros.

**Fíjese en algo curioso:** el 33% del art. 408 **supera** el 30% del art. 366-1. Eso confirma que el 30% es el techo de **una facultad específica** (crear retenciones sobre ingresos del exterior), no un límite general a todas las tarifas.

**Ojo:** el art. 416 excluye de retención los pagos de deuda externa de entidades públicas.""",
"ET-366-1", 2026, art="ET arts. 366-1, 408 y 416",
computos=[200000000, pct(200000000, 30), pct(200000000, 33)])

add("¿El leasing se rige por la retención de arrendamientos o por la de rendimientos financieros?",
"""Por la de **rendimientos financieros**, no por la de arrendamientos.

El art. 366-2 del ET lo dice de forma expresa: "Los ingresos por concepto del servicio de **arrendamiento financiero**, tendrán el **mismo tratamiento en materia de retención en la fuente**, que se aplique a los **rendimientos financieros**".

**Por qué importa la diferencia.** Son dos conceptos con regímenes distintos:

| Concepto | Norma | Quién fija la tarifa |
|---|---|---|
| Arrendamiento | art. 392 | el Gobierno, con techo del **20%** |
| Rendimientos financieros | art. 395 | el Gobierno, sin techo en ese artículo |

**Ejemplo.** Canon de leasing con componente financiero de $12.000.000:

1. Se trata como **rendimiento financiero** (art. 395)
2. La base es el **valor bruto** del componente financiero (art. 396)
3. Se aplica la tarifa vigente para rendimientos financieros
4. **No** se aplica la tarifa de arrendamiento del art. 392

**Ojo con un caso distinto que no se debe confundir.** El art. 408 tiene una tarifa del **1%** para **leasing de naves, helicópteros y aerodinos** celebrado con empresas extranjeras sin domicilio en Colombia. Ese es un supuesto de **pago al exterior**, no de leasing interno.

**Y con la base.** El art. 396 permite aplicar el porcentaje sobre el valor bruto del rendimiento, sin descontar comisiones ni gastos.""",
"ET-366-2", 2026, art="ET arts. 366-2, 392, 395, 396 y 408",
computos=[12000000])

add("¿Qué es un autorretenedor y quién lo autoriza?",
"""Es un agente que se practica la retención **a sí mismo**, y lo autoriza la DIAN.

El **parágrafo 1 del art. 368** del ET: radica en el **Director de Impuestos y Aduanas Nacionales** la competencia para **autorizar o designar** a las personas o entidades que deberán actuar como **autorretenedores**, y para **suspender la autorización** cuando a su juicio no se garantice el pago de los valores autorretenidos.

**Qué implica.** La autorretención no es una opción del contribuyente: requiere autorización de la DIAN.

**Ejemplo.** Una sociedad autorizada como autorretenedora:

1. En lugar de que el cliente le retenga, ella misma calcula y "retiene" sobre sus propios ingresos
2. Consigna y declara esos valores
3. El cliente paga sin retener

**Y el parágrafo 2 del art. 368** agrega otro supuesto: el Gobierno podrá designar como agentes a quienes **efectúen el pago o abono en cuenta a nombre o por cuenta de un tercero**, o en calidad de **financiadores** de la operación, aunque no intervengan directamente en la transacción.

**Ojo:** la suspensión de la autorización opera cuando no se garantiza el pago. Es una facultad de control, no una sanción automática.""",
"ET-368", 2026, art="ET arts. 368 y 375")

add("¿Qué pasa si una entidad pública me paga y no me retiene?",
"""El agente responde por lo que estaba obligado a retener.

El art. 370 del ET: no realizada la retención, el agente **responderá por la suma que está obligado a retener**, sin perjuicio de su **derecho de reembolso** contra el contribuyente cuando satisfaga la obligación.

**Y el art. 371** establece responsabilidad **solidaria** por las sanciones entre la persona natural encargada de hacer la retención y la persona jurídica que tiene el carácter de retenedor.

**Qué significa para usted.** Que no le hayan retenido **no lo libera** de declarar ese ingreso: usted debe incluirlo y pagar el impuesto. La retención era un anticipo; sin ella, el saldo a pagar es mayor.

**Ejemplo.** Pago de $50.000.000 de una entidad pública sin retención del 10% (honorarios):

1. Usted declara los $50.000.000 completos
2. No tiene $5.000.000 de retención que imputar
3. Paga el impuesto sin ese anticipo

**Ojo:** la entidad, por su lado, responde ante la DIAN por los $5.000.000 que debió retener, aunque a usted ya le haya pagado el total.

**Y el art. 437-3** tiene la misma lógica para la retención de IVA.""",
"ET-370", 2026, art="ET arts. 370, 371 y 437-3",
computos=[50000000, pct(50000000, 10)])

add("¿Qué responsabilidad tiene el contador que no practicó la retención?",
"""Puede haber **responsabilidad solidaria por las sanciones**.

El art. 371 del ET: para el pago de las **sanciones pecuniarias**, se establece responsabilidad solidaria:
- **a)** entre la **persona natural encargada de hacer las retenciones** y la **persona jurídica** que tenga legalmente el carácter de retenedor;
- **b)** entre la persona natural encargada y el **dueño de la empresa** si esta carece de personería jurídica;
- **c)** en los demás casos que el artículo enumera.

**Qué significa.** Quien ejecuta materialmente la retención (el contador, el tesorero) puede ser cobrado solidariamente por la sanción, junto con la empresa.

**Diferencia con el art. 370.** El art. 370 se refiere a la **suma que debió retenerse** (obligación tributaria); el art. 371, a las **sanciones**. Son dos frentes y pueden coexistir.

**Ejemplo.** Empresa que no retuvo $8.000.000 en el año:

1. La empresa responde por los $8.000.000 (art. 370)
2. La sanción puede cobrarse solidariamente al contador y a la empresa (art. 371)

**Ojo:** la solidaridad es por las **sanciones**, no por el impuesto. Y el contador conserva su derecho de repetición según el vínculo contractual, que es un tema civil, no tributario.""",
"ET-371", 2026, art="ET arts. 370 y 371", computos=[8000000, 370])

add("¿Cuándo la retención la puede hacer un tercero que no participa en la operación?",
"""Cuando el Gobierno lo designe como agente, según el **parágrafo 2 del art. 368**.

El texto: "Además de los agentes de retención enumerados en este artículo, el Gobierno podrá designar como tales a quienes **efectúen el pago o abono en cuenta a nombre o por cuenta de un tercero** o **en su calidad de financiadores de la respectiva operación**, aunque **no intervengan directamente** en la transacción que da lugar al impuesto objeto de la retención."

**Qué rompe esta regla.** La idea general del art. 368 es que el agente es quien **interviene** en la operación. El parágrafo 2 permite designar a quien **paga por cuenta de otro** o **financia**, aunque no intervenga.

**Ejemplo.** Una entidad financiera que paga por cuenta de un tercero en una operación de compraventa: puede ser designada agente aunque no sea parte del contrato.

**Y el parágrafo 3** agrega otro caso: las **personas jurídicas y naturales exportadoras de servicios de entretenimiento para adulto a través del sistema webcam**, que mediante contrato de mandato practiquen la retención por servicios al mandante, conforme al art. 392.

**Ojo:** la designación es una facultad del Gobierno; no opera automáticamente por el hecho de pagar por cuenta de otro.""",
"ET-368", 2026, art="ET arts. 368 y 392")

add("¿Los consorcios y uniones temporales son agentes de retención?",
"""**Sí**, están en la lista del art. 368 del ET.

El artículo enumera: las **entidades de derecho público**, los **fondos de inversión**, los **fondos de valores**, los **fondos de pensiones de jubilación e invalidez**, los **consorcios**, las **comunidades organizadas**, las **uniones temporales** y las **demás personas naturales o jurídicas, sucesiones ilíquidas y sociedades de hecho**, que **por sus funciones intervengan** en actos u operaciones en los cuales deban, por expresa disposición legal, efectuar la retención.

**Los dos requisitos siguen aplicando:** intervención en la operación y mandato legal expreso.

**Ejemplo.** Un consorcio que contrata servicios de consultoría:

1. Es agente de retención por estar en la lista
2. Debe retener sobre el pago, según el concepto (art. 392)
3. Declara y consigna como cualquier agente (arts. 376 y 382)

**Ojo:** la enumeración incluye figuras sin personería jurídica propia (consorcios, uniones temporales, comunidades organizadas). Eso no las exime: el artículo las nombra expresamente.

**Y el art. 372** prevé solidaridad cuando hay vinculación económica entre retenedor y contribuyente, con mención expresa de las sociedades de responsabilidad limitada y sus socios.""",
"ET-368", 2026, art="ET arts. 368, 372 y 382")

add("¿Un fondo de pensiones retiene sobre los rendimientos que distribuye?",
"""**Sí.** El art. 368-1 del ET regula esa retención.

El texto: los **fondos** del art. 23-1, o las **sociedades que los administren**, o las **entidades financieras que realicen pagos a los inversionistas**, según lo establezca el Gobierno nacional, **efectuarán la retención en la fuente que corresponda a los ingresos que distribuyan** entre los suscriptores o partícipes, **al momento del pago**.

**La salvedad:** salvo en los casos en los que **no se admita el diferimiento del ingreso**, en los términos del artículo.

**Ejemplo.** Fondo que distribuye rendimientos de $10.000.000 a un partícipe:

1. La retención se practica **al momento del pago**
2. La tarifa es la que corresponda al concepto (rendimientos financieros, art. 395)
3. El fondo (o quien administre) es el agente

**Y el art. 368** incluye a los **fondos de inversión, fondos de valores y fondos de pensiones** en la lista de agentes.

**Ojo:** la retención no la hace el inversionista ni se difiere a su declaración: se practica en la distribución, en cabeza de quien paga.""",
"ET-368-1", 2026, art="ET arts. 23-1, 368 y 368-1",
computos=[10000000])

add("¿Qué pasa si el beneficiario de un pago está en el exterior y no tiene renta de fuente nacional?",
"""No hay retención, pero hay que **demostrarlo**.

El art. 418 del ET: no habrá retención sobre los pagos o abonos en cuenta que **no correspondan a rentas o ganancias ocasionales de fuente nacional**, hecho que **deberá demostrarse** cuando la Dirección General de Impuestos Nacionales lo exija.

**La carga de la prueba es del pagador.** La afirmación "no es de fuente nacional" no basta: hay que soportarla.

**Cómo se articula con el art. 406.** Ese artículo obliga a retener a quienes paguen rentas **sujetas a impuesto en Colombia** a favor de:
1. sociedades u otras entidades extranjeras sin domicilio;
2. personas naturales extranjeras sin residencia;
3. sucesiones ilíquidas de extranjeros no residentes.

La clave está en "**sujetas a impuesto en Colombia**": si la renta no es de fuente nacional, no hay sujeción.

**Ejemplo.** Pago a una empresa extranjera por un servicio prestado y aprovechado íntegramente fuera del país: no se retiene, pero debe conservarse la prueba del análisis.

**Ojo:** documente **antes** de pagar. Reconstruir el análisis después de un requerimiento es mucho más débil.""",
"ET-418", 2026, art="ET arts. 406 y 418")

add("¿Puedo descontar el gasto del exterior si no consigné la retención?",
"""**Queda expuesto.** El art. 419 del ET exige conservar el comprobante de consignación.

El texto: sin perjuicio de los requisitos para la aceptación de gastos en el exterior con relación de causalidad con rentas de fuente dentro del país, el contribuyente debe **conservar el comprobante de consignación de lo retenido** a título de renta, **si lo pagado constituye para su beneficiario ingreso gravable en Colombia**, y **cumplir las regulaciones del régimen cambiario**.

**Qué significa.** Si el pago es ingreso gravable en Colombia y no consignó la retención, no tiene el comprobante que la norma exige como soporte.

**Ejemplo.** Consultoría de $100.000.000 a una sociedad extranjera, con retención del 20%:

1. Retención debida: $20.000.000
2. Sin comprobante de consignación, la deducción queda sin soporte
3. La DIAN puede rechazar el gasto

**Ojo con el orden de los hechos:** primero se consigna, después se conserva el comprobante. Consignar tarde genera intereses (art. 377).

**Y si el pago no es ingreso gravable en Colombia**, la exigencia del comprobante no aplica (art. 418), pero las reglas cambiarias siguen vigentes.""",
"ET-419", 2026, art="ET arts. 377, 418 y 419",
computos=[100000000, pct(100000000, 20)])
