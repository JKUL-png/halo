# -*- coding: utf-8 -*-
"""Lote 9: UVT - valor por ano, conversion y umbrales (20 ejemplos).

Cada ejemplo parte de un caso distinto, no de la plantilla "cuanto son X UVT".
"""
from common import ex, uvt, pct, money, conv, ret_dividendos

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Cuál fue el valor de la UVT en 2024, 2025 y 2026?",
"""Estos son los tres valores que cubre la fuente consultada:

| Año | UVT | Norma |
|---|---|---|
| 2024 | **$47.065** | Resolución DIAN 000187 de 2023 |
| 2025 | **$49.799** | Resolución DIAN 000193 de 2024 |
| 2026 | **$52.374** | Resolución DIAN 000238 de 2025 |

**Las frases literales del artículo 1 de cada resolución:**
- 2024: "Fijar en cuarenta y siete mil sesenta y cinco pesos ($47.065) el valor de la Unidad de Valor Tributario (UVT) que regirá durante el año 2024."
- 2025: "Fijar en cuarenta y nueve mil setecientos noventa y nueve pesos ($49.799) el valor de la Unidad de Valor Tributario (UVT) que regirá durante el año 2025."
- 2026: "Fijar en cincuenta y dos mil trescientos setenta y cuatro pesos ($52.374) el valor de la Unidad de Valor Tributario -UVT que regirá durante el año 2026".

**Variación entre años:** de 2024 a 2025 subió $2.734; de 2025 a 2026 subió $2.575.

**Consecuencia práctica.** Toda cifra en UVT se convierte con la UVT **del año del hecho** que se está liquidando, no con la del año en que se hace la consulta.""",
"UVT-2026", 2026,
art="Resoluciones DIAN 000187 de 2023, 000193 de 2024 y 000238 de 2025",
computos=[2734, 2575, 1400])

add("¿Cuánto subió la UVT de 2025 a 2026 y en qué porcentaje?",
"""Subió **$2.575**, un **5,17%**.

**Los datos:** la UVT de 2025 fue de $49.799 (Resolución DIAN 000193 de 2024) y la de 2026 es de $52.374 (Resolución DIAN 000238 de 2025).

**Cálculo.**

1. Diferencia absoluta: $52.374 − $49.799 = **$2.575**
2. Variación porcentual: ($2.575 ÷ $49.799) × 100 = **5,17%**

**Qué explica ese aumento.** El art. 868 del ET: el valor de la UVT se reajusta anualmente en la variación del **índice de precios al consumidor para ingresos medios** certificado por el DANE, en el período comprendido entre el **1 de octubre del año anterior al gravable** y la misma fecha del año inmediatamente anterior a este.

**Consecuencia.** Todos los topes expresados en UVT suben en la misma proporción: los de renta, los de IVA, los umbrales de retención y las bases de juegos de suerte y azar.

**Ejemplo.** El tope de 1.400 UVT para no declarar renta pasó de $69.719.000 (2025) a $73.324.000 (2026).""",
"UVT-2026", 2026,
art="ET art. 868 y Resoluciones DIAN 000193 de 2024 y 000238 de 2025",
computos=[2575, uvt(1400, 2025), uvt(1400, 2026), 1400])

add("Hice una operación con UVT. ¿Cómo la paso a pesos sin equivocarme?",
"""Se multiplica por la UVT **del año correspondiente** y se aplica la regla de aproximación del art. 868.

**El procedimiento, en tres pasos:**

1. Identificar el **año** del hecho o del período gravable.
2. Multiplicar: `valor en pesos = número de UVT × UVT del año`.
3. Aplicar el art. 868 **al resultado en pesos**:
   - hasta $100: entero más próximo;
   - entre $100 y $10.000: múltiplo de 100;
   - más de $10.000: múltiplo de 1.000.

**Ejemplo completo.** 240 UVT del año 2026:

1. UVT 2026: $52.374
2. Producto: 240 × $52.374 = $12.569.760
3. El resultado pasa de $10.000 → múltiplo de mil
4. **$12.570.000**

**El error más común** es aplicar el tramo según la cifra en UVT ("240 es pequeño, entonces múltiplo de 100"). El tramo se decide por el **resultado en pesos**.

**Y el segundo error** es usar la UVT del año equivocado. 240 UVT en 2024 son $11.295.600 → $11.296.000, no $12.570.000.""",
"ET-868", 2026, computos=[uvt(240, 2026), uvt(240, 2024), 240, 11295600])

add("Mi pensión mensual es de $60.000.000. ¿Cuánto es el umbral de 1.000 UVT que se resta?",
"""**$52.374.000.**

**Por qué ese umbral.** El numeral 5 del art. 206 del ET: las pensiones están gravadas **solo en la parte del pago mensual que exceda de 1.000 UVT**.

**Cálculo del umbral en 2026.**

1. UVT 2026 (Resolución DIAN 000238 de 2025): $52.374
2. 1.000 × $52.374 = $52.374.000
3. Art. 868: el resultado ya es múltiplo de mil, así que no cambia

**Aplicado a su pensión.**

1. Pensión: $60.000.000
2. Parte exenta: $52.374.000
3. Parte gravada: $60.000.000 − $52.374.000 = **$7.626.000** mensuales

**Ojo con el año.** El umbral en UVT no cambia, pero su equivalente en pesos sí: en 2024 eran $47.065.000 y en 2025, $49.799.000. Usar la cifra de otro año cambia el resultado.""",
"ET-206", 2026, computos=[uvt(1000, 2026), uvt(1000, 2024), uvt(1000, 2025), 7626000])

add("Me van a pagar cesantías y mi promedio mensual fue de $20.000.000. ¿Supero las 350 UVT?",
"""**Sí, las supera.** En 2026 el tope de 350 UVT equivale a **$18.331.000**, y su promedio de $20.000.000 está por encima.

**Cálculo del tope.**

1. UVT 2026: $52.374
2. 350 × $52.374 = $18.330.900
3. Art. 868: más de $10.000 → múltiplo de mil → **$18.331.000**

**Qué consecuencia tiene superarlo.** El numeral 4 del art. 206 del ET ya no exime la cesantía por completo: entra a la tabla de parte no gravada.

**Para ubicar su rango**, hay que expresar el promedio en UVT:

1. $20.000.000 ÷ $52.374 ≈ **382 UVT**
2. Ese valor cae entre 350 y 410 UVT
3. Parte no gravada: **90%**

**Ejemplo.** Si la cesantía es de $25.000.000, quedan exentos $22.500.000 y $2.500.000 son gravados.

**Ojo:** el promedio se mide en los **seis últimos meses de vinculación**.""",
"ET-206", 2026, computos=[uvt(350, 2026), 20000000, 382, pct(25000000, 90)])

add("Tengo apartamento e inversiones. ¿Cómo sé si mi patrimonio pasa de 4.500 UVT?",
"""Convierta el tope a pesos **del año gravable** y compárelo con su patrimonio bruto al **último día del año**.

**El tope de 4.500 UVT en 2026.**

1. UVT 2026: $52.374
2. 4.500 × $52.374 = $235.683.000
3. Art. 868: ya es múltiplo de mil

**Dónde se usa ese tope:**
- art. 592, numeral 1: personas naturales no responsables de IVA, con ingresos brutos inferiores a 1.400 UVT **y patrimonio que no exceda 4.500 UVT**;
- art. 593, numeral 1: asalariados con patrimonio que no exceda **4.500 UVT**.

**Cómo cambia por año:**

| Año | 4.500 UVT |
|---|---|
| 2024 | $211.793.000 |
| 2025 | $224.096.000 |
| 2026 | $235.683.000 |

**Ejemplo.** Patrimonio de $220.000.000:

- en **2025** superaba el tope ($224.096.000)? No: $220.000.000 < $224.096.000, así que cumplía;
- en **2024** sí lo superaba ($211.793.000), y por esa sola razón quedaba obligado a declarar.

**Ojo:** se mide el patrimonio **bruto**, no el líquido, y al cierre del año.""",
"ET-592", 2026, art="ET arts. 592 y 593",
computos=[uvt(4500, 2026), uvt(4500, 2024), uvt(4500, 2025), 220000000])

add("Soy comerciante persona natural. ¿Desde qué monto debo empezar a practicar retención?",
"""Desde que en el **año inmediatamente anterior** haya tenido **patrimonio bruto o ingresos brutos superiores a 30.000 UVT**.

**El umbral en 2026:** 30.000 × $52.374 = **$1.571.220.000**.

**Qué dice el art. 368-2 del ET.** Las personas naturales que tengan la calidad de **comerciantes** y que en el año inmediatamente anterior tuvieran patrimonio bruto o ingresos brutos superiores a 30.000 UVT también deben practicar retención en la fuente, sobre los pagos o abonos en cuenta por los conceptos de los **arts. 392, 395 y 401**, a las tarifas vigentes de cada uno.

**Dos detalles que definen el caso:**
1. la norma dice **"o"**: basta superar uno de los dos;
2. se mira el **año anterior**, no el actual.

**Ejemplo.** Comerciante con ingresos de $1.600.000.000 en 2025: supera el umbral de $1.493.970.000 de ese año y debe retener durante 2026.

**Ojo:** la retención solo aplica a los conceptos de esos tres artículos, no a cualquier pago.""",
"ET-368-2", 2026, computos=[uvt(30000, 2026), uvt(30000, 2024), uvt(30000, 2025), 1600000000])

add("¿Qué significa que mis ventas superen las 3.500 UVT para la DIAN?",
"""Que la DIAN puede **reclasificarlo oficiosamente** como responsable de IVA.

**El umbral en 2026:** 3.500 × $52.374 = **$183.309.000**.

**El art. 508-1 del ET** permite a la Administración reclasificar a los no responsables en responsables cuando cuente con información objetiva que lo evidencie. Entre las circunstancias que menciona: que **formalmente se cambie de establecimiento de comercio pero en la práctica siga funcionando el mismo negocio** y las ventas sean iguales o superen las **3.500 UVT**.

**Qué busca.** Evitar que un negocio se fragmente en varios establecimientos para mantenerse bajo el umbral de responsabilidad.

**Ejemplo.** Un negocio que cierra y abre al lado con otro nombre, pero con las mismas ventas y los mismos clientes: si supera $183.309.000 en 2026, la DIAN puede reclasificarlo.

**Y el art. 508-2** fija el efecto temporal: se pasa a ser responsable **desde el inicio del período siguiente** a aquel en que se dejaron de cumplir los requisitos, salvo la excepción del inciso 2 del parágrafo 3 del art. 437.

**Ojo:** no es una sanción automática; es una facultad de control.""",
"ET-508-1", 2026, art="ET arts. 437, 508-1 y 508-2",
computos=[uvt(3500, 2026), uvt(3500, 2024), uvt(3500, 2025)])

_r80 = ret_dividendos(80000000)
add("Recibí $80.000.000 de dividendos. ¿Paso el umbral de 1.090 UVT?",
f"""**Sí lo pasa.** En 2026 el umbral de 1.090 UVT equivale a **$57.088.000**, y $80.000.000 está por encima.

**Cálculo del umbral.**

1. UVT 2026: $52.374
2. 1.090 × $52.374 = $57.087.660
3. Art. 868: más de $10.000 → múltiplo de mil → **$57.088.000**

**Qué implica pasarlo.** El parágrafo del art. 242 del ET fija la tabla de retención sobre dividendos brutos:
- de 0 a **1.090 UVT**: tarifa marginal **0%**, retención **0%**;
- más de 1.090 UVT: tarifa marginal **15%**, calculada como **(dividendos en UVT − 1.090 UVT) × 15%**.

**Ejemplo exacto con sus $80.000.000.**

1. UVT enteras: $80.000.000 ÷ $52.374 = **{money(_r80[1])} UVT**
2. Exceso sobre 1.090: {money(_r80[1])} − 1.090 = **{_r80[2]} UVT**
3. Ese exceso en pesos: {_r80[2]} × $52.374 = **${money(_r80[3])}**
4. Retención: ${money(_r80[3])} × 15% = **${money(_r80[0])}**

**Ojo:** la tabla aplica **independientemente del número de cuotas** en que se fraccione el pago.""",
"ET-242", 2026, computos=[uvt(1090, 2026), uvt(1090, 2024), uvt(1090, 2025),
                          80000000, _r80[0], _r80[1], _r80[2], _r80[3]])

add("Me gané $3.000.000 en una rifa. ¿Me practican retención?",
"""**Sí**, porque el premio supera el umbral de **48 UVT**.

**El umbral en 2026.**

1. UVT 2026: $52.374
2. 48 × $52.374 = $2.513.952
3. Art. 868: más de $10.000 → múltiplo de mil → **$2.514.000**

**La regla.** El art. 404-1 del ET: la retención sobre pagos por **loterías, rifas, apuestas y similares** se efectúa cuando el valor del pago **sea superior a 48 UVT**.

Sus $3.000.000 superan los $2.514.000, así que sí hay retención.

**Cuándo se practica.** El art. 402: en el **momento del pago**, por la persona natural o jurídica encargada de pagar.

**Y la tarifa.** Para ganancias ocasionales, el art. 415 fija el **10%** sobre el valor bruto. Sobre $3.000.000 serían **$300.000**.

**Ojo con el umbral de otro año:** en 2024 eran $2.259.000 y en 2025, $2.390.000. Un premio de $2.400.000 habría quedado sin retención en 2024 y con retención en 2025.""",
"ET-404-1", 2026, art="ET arts. 402, 404-1 y 415",
computos=[uvt(48, 2026), uvt(48, 2024), uvt(48, 2025), pct(3000000, 10)])

add("Me indemnizaron por despido y gano $12.000.000 al mes. ¿Me aplican el 20%?",
"""**Sí.** Supera el umbral de 204 UVT, que en 2026 equivale a **$10.684.000**.

**El umbral.**

1. UVT 2026: $52.374
2. 204 × $52.374 = $10.684.296
3. Art. 868: más de $10.000 → múltiplo de mil → **$10.684.000**

**La regla.** El art. 401-3 del ET: las indemnizaciones derivadas de una **relación laboral o legal y reglamentaria** están sometidas a retención del **20%** para trabajadores que devenguen ingresos **superiores a 204 UVT**.

Su ingreso de $12.000.000 supera los $10.684.000, así que aplica.

**Ejemplo.** Indemnización de $40.000.000:

1. Base: $40.000.000
2. Tarifa 20%
3. Retención: **$8.000.000**
4. Neto: $32.000.000

**Ojo con qué se mide.** La condición se evalúa por el **ingreso del trabajador**, no por el monto de la indemnización. Una indemnización pequeña a un trabajador de altos ingresos sí queda gravada.

**Y el artículo remite** al art. 27 de la Ley 488 de 1998, que puede modificar el tratamiento.""",
"ET-401-3", 2026, computos=[uvt(204, 2026), uvt(204, 2024), uvt(204, 2025),
                          pct(40000000, 20), 40000000])

add("Vendo chance todos los días. ¿Cuándo me empiezan a retener el 3%?",
"""Cuando sus **ingresos diarios superen 5 UVT**, es decir **$262.000** en 2026.

**El umbral.**

1. UVT 2026: $52.374
2. 5 × $52.374 = $261.870
3. Art. 868: **fíjese en el tramo**: aunque 5 UVT suenan a una cifra pequeña, el resultado en pesos ($261.870) **pasa de $10.000**, así que va al múltiplo de **mil** → **$262.000**

**La regla.** El art. 401-1 del ET: los ingresos de los **colocadores independientes** están sometidos a retención por renta al **3%**, y esa retención **solo se aplica cuando los ingresos diarios de cada colocador excedan de 5 UVT**.

**Quién retiene.** El mismo artículo: las **empresas operadoras o distribuidoras de juegos de suerte y azar**.

**Ejemplo.** Un día con ventas de $400.000:

1. Supera el umbral de $262.000
2. Retención: $400.000 × 3% = **$12.000**

**Ojo:** el umbral es **diario**, así que se evalúa día por día, no con el promedio del mes.""",
"ET-401-1", 2026, computos=[uvt(5, 2026), uvt(5, 2024), uvt(5, 2025), pct(400000, 3)])

add("Mi salario del año fue de $200.000.000. ¿Cuánto es el tope de la renta exenta del 25%?",
"""El tope es de **790 UVT**, que en 2026 equivalen a **$41.375.000**.

**Cálculo del tope.**

1. UVT 2026: $52.374
2. 790 × $52.374 = $41.375.460
3. Art. 868: más de $10.000 → múltiplo de mil → **$41.375.000**

**Aplicado a su caso.** El numeral 10 del art. 206 del ET exime el **25% de los pagos laborales**, limitado anualmente a 790 UVT:

1. 25% de $200.000.000 = $50.000.000
2. Tope: **$41.375.000**
3. Se toma el menor: **$41.375.000**

**El orden importa.** El artículo dice que la renta exenta se calcula **una vez se detraigan** los ingresos no constitutivos de renta, las deducciones y las demás rentas exentas distintas de esta. Es decir, el 25% se aplica **al final**, no sobre el total bruto.

**Y el parágrafo 2** prohíbe aplicarla sobre cesantías, sobre ingresos ya excluidos por otra norma, ni sobre la parte gravable de las pensiones.

**Ojo:** esta renta exenta compite con las demás dentro del límite del 40%/1.340 UVT del art. 336.""",
"ET-206", 2026, art="ET arts. 206 y 336",
computos=[uvt(790, 2026), uvt(790, 2024), uvt(790, 2025), pct(200000000, 25), 1340])

add("Con ingresos altos, ¿me limita más el 40% o el tope de 1.340 UVT?",
"""Con ingresos altos, **el tope de 1.340 UVT**. En 2026 equivale a **$70.181.000**.

**Cálculo del tope.**

1. UVT 2026: $52.374
2. 1.340 × $52.374 = $70.181.160
3. Art. 868: más de $10.000 → múltiplo de mil → **$70.181.000**

**Dónde se cruzan los dos límites** (art. 336, numeral 3, del ET). El 40% iguala al tope cuando los ingresos son:

$70.181.000 ÷ 40% = **$175.452.500**

- **Por debajo** de ese ingreso, manda el 40%.
- **Por encima**, manda el tope de 1.340 UVT.

**Ejemplo con $300.000.000 de ingresos:**

1. 40% = $120.000.000
2. Tope en UVT = **$70.181.000**
3. Se toma el menor: **$70.181.000**

**Ejemplo con $150.000.000:**

1. 40% = $60.000.000
2. Tope = $70.181.000
3. Se toma el menor: **$60.000.000** (aquí manda el 40%)

**Ojo:** la deducción por dependientes (72 UVT por cada uno, hasta 4) es **adicional** a este límite.""",
"ET-336", 2026, computos=[uvt(1340, 2026), uvt(1340, 2024), uvt(1340, 2025),
                          pct(300000000, 40), pct(150000000, 40), 175452500])

add("Tengo dos hijos dependientes. ¿Cuánto me deducen en la declaración de renta?",
"""**$7.542.000** por los dos, con la UVT de 2026.

**La regla.** El numeral 3 del art. 336 del ET permite deducir **72 UVT por dependiente, hasta un máximo de 4 dependientes**, **en adición** al límite del 40%/1.340 UVT.

**Cálculo.**

1. Por dependiente: 72 × $52.374 = $3.770.928 → **$3.771.000**
2. Dos dependientes: 2 × $3.771.000 = **$7.542.000**
3. En UVT: 144 UVT

**Con el máximo de 4 dependientes:** 288 UVT × $52.374 = $15.083.712 → **$15.084.000**.

**Ojo con no confundir dos deducciones distintas:**
- en la **declaración anual**: 72 UVT por dependiente, hasta 4 (art. 336);
- en la **retención mensual**: 10% de los ingresos brutos del mes, con tope de 32 UVT (art. 387).

Son reglas diferentes para momentos diferentes, y la del art. 387 no se acumula con la del art. 336 en el mismo cálculo.

**Y recuerde:** quién cuenta como dependiente lo define el parágrafo 2 del art. 387.""",
"ET-336", 2026, art="ET arts. 336 y 387", computos=[uvt(72, 2026), uvt(288, 2026), 7542000, 144, 288])

add("Compré $800.000.000 con factura electrónica. ¿Cuánto puedo deducir por el 1%?",
"""**$8.000.000**, y está dentro del tope de 240 UVT.

**Cálculo.**

1. Deducción: 1% de $800.000.000 = **$8.000.000**
2. Tope: 240 UVT × $52.374 = $12.569.760 → **$12.570.000** (2026)
3. Como $8.000.000 no supera el tope, se deduce el 1% completo

**Qué permite.** El numeral 5 del art. 336 del ET: deducción del **1% del valor de las adquisiciones**, sin exceder **240 UVT** en el año, **independientemente de que tenga o no relación de causalidad** con la actividad productora de renta.

**Los cuatro requisitos:**
1. que la compra **no** se haya pedido como costo, deducción, IVA descontable, renta exenta, descuento tributario u otro beneficio;
2. **factura electrónica de venta con validación previa**, identificando al adquirente con nombres, apellidos y NIT;
3. pago con **tarjeta débito/crédito** o medio electrónico con entidad vigilada por la Superintendencia Financiera, **dentro del período** en que se pide la deducción;
4. que la factura la haya expedido un **sujeto obligado**.

**Ventaja:** no está sujeta al límite del 40%/1.340 UVT, no cuenta para la retención y no puede generar pérdidas.""",
"ET-336", 2026, computos=[uvt(240, 2026), uvt(240, 2024), uvt(240, 2025),
                          pct(800000000, 1), 1340])

add("Tengo maquinitas tragamonedas en un local de juegos. ¿Cuál es mi base de IVA?",
"""**$1.048.000 mensuales por máquina**, con la UVT de 2026.

**Cálculo.**

1. UVT 2026: $52.374
2. 20 × $52.374 = $1.047.480
3. Art. 868: más de $10.000 → múltiplo de mil → **$1.048.000**

**Qué dice el art. 420 del ET.** Para los **juegos localizados tales como maquinitas o tragamonedas**, la base gravable mensual es el valor correspondiente a **veinte (20) UVT**.

**El impuesto.** El mismo artículo ordena aplicar la tarifa general del IVA, que para 2026 es el 19% del art. 468:

1. Base: $1.048.000
2. IVA: $1.048.000 × 0,19 = **$199.120** al mes por máquina

**Cuidado con las otras bases del artículo**, porque son distintas según el caso:
- **20 UVT** → juegos localizados tipo maquinitas;
- **10 UVT** → máquinas tragamonedas en locales cuya actividad principal es otra;
- **290 UVT** → mesas de juego;
- **3 UVT** por silla → bingo.

**Ojo:** si su local tiene como actividad principal otra distinta del juego, la base baja a 10 UVT.""",
"ET-420", 2026, art="ET arts. 420 y 468",
computos=[uvt(20, 2026), uvt(20, 2024), uvt(20, 2025), pct(uvt(20, 2026).pesos, 19), 199120])

add("¿Qué pasa si la DIAN no publica la UVT antes del 1 de enero?",
"""El contribuyente **aplica el aumento autorizado**.

El art. 868 del ET: el Director General de la DIAN **publicará mediante resolución antes del primero (1) de enero de cada año** el valor de la UVT aplicable para el año gravable siguiente. **Si no lo publicare oportunamente, el contribuyente aplicará el aumento autorizado.**

**Qué es "el aumento autorizado".** El mismo artículo lo define: la variación del **IPC para ingresos medios** certificada por el DANE, entre el 1 de octubre del año anterior al gravable y la misma fecha del año inmediatamente anterior a este.

**Qué implica.** La falta de publicación no deja el año sin UVT: se reajusta por la fórmula legal y el contribuyente puede aplicarla.

**Ejemplo.** Si para 2027 no hubiera resolución al 1 de enero, se tomaría la UVT de 2026 ($52.374) y se le aplicaría la variación del IPC de ingresos medios del período indicado.

**Ojo:** esto no es una opción del contribuyente; es la regla de cierre que el artículo prevé para el caso de silencio administrativo.""",
"ET-868", 2026)

add("¿Por qué las normas tributarias se expresan en UVT y no en pesos?",
"""Porque la UVT **se actualiza automáticamente** cada año y evita reformar la ley cada vez que sube el costo de vida.

El art. 868 del ET da dos razones en su primer inciso:
1. **unificar y facilitar** el cumplimiento de las obligaciones tributarias;
2. servir como **medida de valor que permite ajustar** los valores de las disposiciones relativas a los impuestos y obligaciones administrados por la DIAN.

Y agrega: **todas las cifras y valores absolutos** aplicables a impuestos, sanciones y en general a los asuntos previstos en las disposiciones tributarias **se expresarán en UVT**.

**La consecuencia.** Una norma que dice "1.400 UVT" no necesita reforma: cambia de valor en pesos cada año sin tocar el texto legal.

**Ejemplo.** El tope de ingresos para no declarar renta:

| Año | En UVT | En pesos |
|---|---|---|
| 2024 | 1.400 | $65.891.000 |
| 2025 | 1.400 | $69.719.000 |
| 2026 | 1.400 | $73.324.000 |

**Por eso:** cuando alguien cita un tope solo en pesos sin decir el año, la cifra es incompleta. Y cuando lo cita en UVT, debe convertir con la UVT del año del hecho.""",
"ET-868", 2026, computos=[uvt(1400, 2024), uvt(1400, 2025), uvt(1400, 2026), 1400])

add("¿Cuál era el valor de la UVT en el año base 2006?",
"""**$20.000.** Así lo dice el art. 868 del ET: "El valor en pesos de la UVT será de **veinte mil pesos ($20.000.00)** (Valor año base 2006)".

**Qué significa "año base".** Es el punto de partida del sistema: desde 2006, la UVT se reajusta cada año con la variación del IPC de ingresos medios.

**Cómo se relaciona con los valores actuales.**

| Año | UVT |
|---|---|
| 2006 (base) | $20.000 |
| 2024 | $47.065 |
| 2025 | $49.799 |
| 2026 | $52.374 |

**Ejemplo.** De $20.000 en 2006 a $52.374 en 2026, la UVT se multiplicó por **2,62**. Eso significa que una norma que en 2006 hablaba de 1.000 UVT ($20.000.000) hoy equivale a **$52.374.000**.

**Ojo con la cifra del texto:** el artículo escribe "$20.000.00" con un punto adicional, que es un error de formato de la fuente; el valor es veinte mil pesos.

**Y no confunda:** el año base sirve para entender la serie, no para convertir. La conversión se hace con la UVT del año del hecho.""",
"ET-868", 2026, computos=[uvt(1000, 2026)])
