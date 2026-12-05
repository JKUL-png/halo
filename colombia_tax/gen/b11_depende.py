# -*- coding: utf-8 -*-
"""Lote 11: casos donde la respuesta es "depende" o "el articulo no lo dice" (23 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Cuál es la tarifa de renta que me corresponde como persona natural?",
"""**Depende de su renta líquida gravable**, y con el material disponible no puedo darle los rangos.

El art. 331 del ET remite la tarifa a la **tabla del art. 241**, y el art. 241 dice que el impuesto se determina "de acuerdo con la siguiente tabla"… pero **la tabla es una imagen** en la fuente consultada (`estatuto_tributario_obj_20.gif`), no texto.

**Qué sí puedo decirle con certeza:**
1. la base es la **renta líquida gravable**, que resulta de sumar las rentas líquidas cedulares (art. 331);
2. las cédulas son tres: general, pensiones y dividendos (art. 330);
3. la tarifa es **progresiva por rangos en UVT**, porque la tabla opera en esa unidad.

**Qué no puedo decirle:** los porcentajes marginales y los límites de cada rango, porque no están en el texto que se me entregó.

**Por qué le digo esto en vez de inventarlo.** Si le doy una tabla de memoria, corro el riesgo de citar rangos que no corresponden al texto vigente. La versión oficial del art. 241 está en el texto vigente del Estatuto.

Para su caso concreto, consulte a un contador.""",
"ET-241", 2026, art="ET arts. 241 y 331")

add("¿Cuánto me van a retener de nómina este mes?",
"""**No puedo calcularlo con el material disponible**, porque la tabla de retención es una imagen.

El art. 383 del ET fija la retención aplicable a los pagos de la relación laboral "de acuerdo con la siguiente tabla", y **la tabla es una imagen** en la fuente consultada (`estatuto_tributario_obj_37.gif`).

**Lo que sí está en el texto:**
- el **procedimiento 1** (art. 385): se busca el valor a retener frente al **intervalo de la tabla** que corresponda a la totalidad de los pagos del mes; si el período es inferior a 30 días, se divide por los días y se multiplica por 30;
- el **procedimiento 2** (art. 386): porcentaje fijo semestral, calculado en junio y diciembre, dividiendo por 13 la sumatoria de los pagos gravables de los 12 meses anteriores;
- las **deducciones** del art. 387 (vivienda, salud hasta 16 UVT mensuales, dependientes hasta el 10% con tope de 32 UVT);
- el **límite del 40%** del art. 388.

**Lo que falta:** los rangos y porcentajes de la tabla. Sin ellos, cualquier cifra sería inventada.

Para su caso concreto, consulte a un contador.""",
"ET-383", 2026, art="ET arts. 383, 385, 386, 387 y 388")

add("Le pagué servicios a una empresa obligada a declarar. ¿Qué tarifa de retención aplico?",
"""**Depende de lo que fije el Gobierno Nacional**: el Estatuto no trae el porcentaje.

El art. 392 del ET distingue:
- **no obligados a declarar**: honorarios y comisiones al **10%**; servicios al **6%**;
- **obligados a declarar**: "la tarifa de retención en la fuente... **será la señalada por el Gobierno Nacional**".

**Es decir:** el artículo fija las tarifas de los no obligados y, para los obligados, remite a la reglamentación. No hay un porcentaje en el texto legal.

**Los topes que sí están en el artículo:**
- honorarios, comisiones y arrendamientos: máximo **20%** del pago;
- servicios no profesionales: máximo **15%**.

**Ejemplo.** Servicios de $10.000.000 a una empresa obligada a declarar: la retención se calcula con la tarifa del decreto vigente, y no puede pasar de $1.500.000 (15%).

**Por qué importa.** Una respuesta que diga "a los obligados a declarar se les retiene el 11%" sin citar el decreto está dando un dato que no viene del artículo.

Para su caso concreto, consulte a un contador.""",
"ET-392", 2026, computos=[pct(10000000, 15)])

add("¿Cuánto es la retención sobre dividendos que recibo?",
"""**Depende de dos cosas:** de la subcédula del dividendo y de la tarifa que fije el Gobierno.

**Lo que el Estatuto sí dice:**

El art. 390 del ET: la tarifa aplicable a los dividendos del **art. 49** será la que **determine el Gobierno Nacional**, y **en ningún caso** podrá sobrepasar el **35%**.

El parágrafo del art. 242 da una tabla concreta para la retención sobre dividendos brutos:
- de 0 a **1.090 UVT**: **0%**;
- más de 1.090 UVT: **15%** marginal sobre el exceso.

**Cuánto es 1.090 UVT en 2026:** 1.090 × $52.374 = $57.087.660 → **$57.088.000**.

**Lo que falta:** la tarifa general que fije el Gobierno para los dividendos del art. 49. El 35% es un **techo**, no la tarifa.

**Ejemplo.** Dividendos de $40.000.000 en 2026: están por debajo de $57.088.000, así que por la tabla del parágrafo del art. 242 la retención sería del **0%**.

Para su caso concreto, consulte a un contador.""",
["ET-390", "ET-242"], 2026, art="ET arts. 49, 242 y 390", computos=[uvt(1090, 2026), 40000000, 1090])

add("¿Qué tarifa de retención aplica a los rendimientos financieros que pago?",
"""**La que fije el Gobierno Nacional**: el art. 395 no trae el porcentaje.

Ese artículo **define el hecho**: establece retención sobre los pagos que hagan personas jurídicas y sociedades de hecho por **rendimientos financieros** (intereses, descuentos, beneficios, ganancias, utilidades y, en general, rendimientos de capital o diferencias entre valor presente y valor futuro), cualesquiera sean las condiciones o denominaciones.

**Y el art. 396** agrega que los porcentajes que fije el Gobierno podrán aplicarse sobre el **valor bruto** del pago.

**Lo que no está:** el porcentaje concreto. Ni el art. 395 ni el art. 396 lo traen.

**Ejemplo.** Intereses de $5.000.000 pagados por una empresa: hay sujeción a retención, y la base es el valor bruto, pero la tarifa debe confirmarse en el decreto vigente.

**Cómo verificarlo.** Busque la tarifa en la reglamentación de retención en la fuente del año, no en el Estatuto.

Para su caso concreto, consulte a un contador.""",
"ET-395", 2026, art="ET arts. 395 y 396", computos=[5000000])

add("¿Qué porcentaje de retención de IVA me aplican por venderle a un gran contribuyente?",
"""**Depende de si hay tarifa especial por decreto.** El art. 437-1 no la fija.

Lo que el artículo sí establece:
1. la retención **puede ser hasta del 50%** del valor del impuesto, según lo que determine el Gobierno;
2. en los pagos en que **no exista retención especial establecida por decreto reglamentario**, se aplica el **15%**;
3. el Gobierno puede disminuir la tarifa para responsables con saldos a favor en los últimos seis períodos.

**Qué significa para su venta.** El gran contribuyente es agente retenedor (art. 437-2, numeral 2), pero **la tarifa concreta** de su bien o servicio está en un decreto que no forma parte de este artículo.

**Ejemplo.** Venta de $1.000.000 más IVA de $190.000:

- sin tarifa especial: retención = $190.000 × 15% = **$28.500**
- si su producto tiene tarifa especial del 50%: $95.000

**El 15% es el valor por defecto**, no la respuesta universal.

Para su caso concreto, consulte a un contador.""",
"ET-437-1", 2026, art="ET arts. 437-1 y 437-2", computos=[pct(1000000, 19), pct(190000, 15), pct(190000, 50)])

add("¿Puedo descontar el IVA de todo lo que compro?",
"""**No: depende del destino de la compra.** Y el artículo que lo decide no es el art. 485, sino los que lo limitan.

El art. 485 enumera los descontables (IVA facturado en bienes muebles y servicios, e IVA pagado en importación), pero **el art. 488 los condiciona**: solo otorga derecho el IVA de adquisiciones que, según las normas de renta, **resulten computables como costo o gasto** y que **se destinen a operaciones gravadas**.

**Y hay más filtros:**
- art. 491: el IVA de **activos fijos** no otorga descuento, salvo el art. 485-2 (hidrocarburos);
- arts. 494 y 495: no son descontables las compras a proveedores con inscripción cancelada, ficticios o inexistentes;
- art. 496: hay plazos para contabilizarlo (bimestral: el período y los tres siguientes);
- art. 490: si el destino es mixto, se imputa proporcionalmente.

**Ejemplo.** Compra de $10.000.000 con IVA de $1.900.000:
- destinada a ventas gravadas → **descontable**;
- destinada a un servicio excluido → **no descontable**;
- es un activo fijo → **no descontable** (salvo art. 485-2).

Para su caso concreto, consulte a un contador.""",
"ET-485", 2026, art="ET arts. 485, 488, 490, 491, 494, 495 y 496", computos=[pct(10000000, 19)])

add("¿Este servicio mío paga IVA?",
"""**Depende de si está en la lista de exceptuados del art. 476.**

La mecánica: el literal c) del art. 420 grava la prestación de servicios en el territorio nacional **"con excepción de los expresamente excluidos"**. La regla es el gravamen; la excepción es la lista.

**El orden de revisión:**
1. ¿es un servicio prestado en Colombia, o desde el exterior con destinatario en Colombia? (art. 420, literales c y parágrafo 3);
2. ¿está en el **art. 476**? Entonces está excluido, no paga;
3. ¿está en el **art. 468-3**? Entonces va al **5%**;
4. si no está en ninguna: **19%** (art. 468).

**Ejemplos del art. 476:** servicios médicos, odontológicos y hospitalarios (numeral 1); educación reconocida (numeral 5); internet residencial estrato 3 (numeral 7); transporte público (numeral 9).

**El error frecuente:** buscar la actividad, no encontrarla y concluir que no hay IVA. La conclusión correcta es la inversa.

**Dígame qué servicio presta y le digo qué artículo revisar.** Para su caso concreto, consulte a un contador.""",
"ET-476", 2026, art="ET arts. 420, 468, 468-3 y 476")

add("¿El producto que vendo está excluido de IVA?",
"""**Depende de su subpartida arancelaria**, no del nombre comercial.

El art. 424 del ET excluye bienes identificados por **nomenclatura arancelaria andina**: 01.03 (porcinos), 07.01 (papas frescas), 07.02 (tomates frescos), entre muchos otros.

**Y hay tres listas distintas que hay que revisar en orden:**
1. **art. 424** → excluidos (no causan);
2. **art. 468-1** → tarifa del **5%**;
3. **art. 477** → exentos (tarifa 0%, con derecho a devolución en los casos del art. 481).

**Por qué la subpartida es la clave.** El mismo producto puede cambiar de tratamiento según su presentación: la papa **fresca o refrigerada** está excluida (07.01), pero un derivado procesado puede estar en otra partida.

**Ejemplo.** El azúcar de la partida 17.01 va al 5%, **excepto** la de la subpartida 17.01.13.00.00, que queda por fuera de esa entrada.

**Qué necesito para responderle:** la subpartida del producto. Sin ella, cualquier respuesta sería una suposición.

Para su caso concreto, consulte a un contador.""",
"ET-424", 2026, art="ET arts. 424, 468-1, 477 y 481")

add("¿Qué retención me practican por un contrato de obra?",
"""**Depende de quién sea el contratista.**

El art. 412 del ET, para los contratos **"llave en mano"** y demás de **confección de obra material**, considera renta de fuente nacional el **valor total del contrato**, y el contratante retiene sobre el **valor bruto** de todos los pagos.

**La tarifa depende del contratista:**
- **sociedades o entidades extranjeras sin domicilio**, personas naturales sin residencia o sucesiones ilíquidas de extranjeros no residentes: **1%**;
- **demás contratistas**: la misma tarifa aplicable a los colombianos residentes o domiciliados, **según las normas vigentes al momento del pago**.

**Y hay un filtro temporal:** el art. 413 limita la aplicación a contratos **celebrados, modificados o prorrogados a partir del 24 de diciembre de 1986**.

**Ejemplo.** Contrato de obra por $500.000.000:
- contratista extranjero sin domicilio → retención de $5.000.000 (1%);
- contratista colombiano → la tarifa vigente para residentes, que el artículo no fija.

Para su caso concreto, consulte a un contador.""",
"ET-412", 2026, art="ET arts. 412 y 413", computos=[pct(500000000, 1)])

add("¿La indemnización que recibí paga impuesto de renta?",
"""**Depende del tipo de indemnización y de su monto.**

**Indemnizaciones laborales (art. 206):**
- por **accidente de trabajo o enfermedad** (numeral 1) y por **maternidad** (numeral 2): exentas, **pero solo hasta el mínimo legal**; el excedente es gravable (parágrafo 1);
- **cesantía e intereses** (numeral 4): exentos hasta 350 UVT de ingreso promedio mensual, y con tabla de porcentajes por encima;
- **indemnizaciones sustitutivas de pensiones** (numeral 5): con el tratamiento de las pensiones.

**Indemnización por despido (retención):** el art. 401-3 grava con **20%** las indemnizaciones de la relación laboral para trabajadores que devenguen más de **204 UVT**.

**Indemnizaciones a extranjeros (art. 401-2):** sometidas a retención si el beneficiario es extranjero sin residencia, salvo las salariales y las de demandas contra el Estado.

**Ejemplo.** Indemnización de $40.000.000 a un trabajador que gana $12.000.000 (supera 204 UVT = $10.684.000 en 2026): retención de $8.000.000.

Para su caso concreto, consulte a un contador.""",
"ET-206", 2026, art="ET arts. 206, 401-2 y 401-3", computos=[uvt(204, 2026), pct(40000000, 20), 40000000, 204])

add("¿Cuándo una persona natural está obligada a practicar retención?",
"""**Depende de dos cosas:** de si es comerciante y de si superó el umbral de 30.000 UVT.

**La regla general (art. 368 del ET):** son agentes de retención, entre otros, "las demás **personas naturales** o jurídicas, sucesiones ilíquidas y sociedades de hecho, que por sus funciones intervengan en actos u operaciones" en los que deban retener **por expresa disposición legal**.

**La regla específica (art. 368-2):** las personas naturales que tengan la calidad de **comerciantes** y que en el **año inmediatamente anterior** tuvieran **patrimonio bruto o ingresos brutos superiores a 30.000 UVT** también deben practicar retención, sobre los pagos por los conceptos de los **arts. 392, 395 y 401**.

**El umbral en 2026:** 30.000 × $52.374 = **$1.571.220.000**.

**Ejemplo.**

| Situación | ¿Retiene? |
|---|---|
| Comerciante con ingresos de $2.000.000.000 en 2025 | **Sí**, en 2026 |
| Comerciante con ingresos de $800.000.000 | No por esa regla |
| Persona natural asalariada, sin actividad comercial | No por esa regla |

**Ojo con el alcance.** El art. 368-2 limita la retención a esos tres artículos (honorarios y comisiones, rendimientos financieros y otros ingresos tributarios). No convierte al comerciante en agente para cualquier pago.

Para su caso concreto, consulte a un contador.""",
"ET-368-2", 2026, art="ET arts. 368 y 368-2",
computos=[uvt(30000, 2026), 2000000000, 800000000])

add("¿La financiación de una empresa del mismo grupo entra en la base del IVA?",
"""**Depende de si la entidad que financia está vigilada.**

El art. 449 del ET mete en la base la **financiación otorgada por una empresa económicamente vinculada** al responsable de la operación gravada, y amplía el concepto de vinculación: hay tal cuando el **40% o más** de los ingresos operacionales de la entidad financiera provienen de financiar operaciones del responsable o sus vinculados.

**Pero el art. 449-1 exceptúa:** la financiación de una sociedad vinculada **no forma parte de la base** cuando esa sociedad financiera **es vigilada por la Superintendencia Bancaria**.

**Ejemplo.** Venta de $20.000.000 con intereses de $800.000:

| Quién financia | Base | IVA (19%) |
|---|---|---|
| Vinculado **no** vigilado | $20.800.000 | $3.952.000 |
| Vinculado **vigilado** | $20.000.000 | $3.800.000 |

**Diferencia:** $152.000 de IVA en el ejemplo.

**Y no olvide el parágrafo del art. 447:** los intereses que financian **el impuesto** no integran la base, aunque el financiador no sea vinculado.

Para su caso concreto, consulte a un contador.""",
"ET-449-1", 2026, art="ET arts. 447, 449 y 449-1", computos=[pct(20800000, 19), pct(20000000, 19)])

add("¿Tengo que declarar renta este año?",
"""**Depende de cuatro pruebas distintas**, y basta con fallar una para quedar obligado.

**Prueba 1 — art. 592, numeral 1:** no ser responsable de IVA **y** ingresos brutos **inferiores a 1.400 UVT** **y** patrimonio bruto **no superior a 4.500 UVT**.

**Prueba 2 — art. 593 (asalariados):** al menos **80%** de los ingresos de relación laboral, patrimonio **hasta 4.500 UVT** y no ser responsable de IVA.

**Prueba 3 — art. 594-3:** consumos con tarjeta de crédito, total de compras y consumos, y consignaciones bancarias, **cada uno hasta 1.400 UVT**.

**Prueba 4 — art. 594:** si es asalariado no declarante, el certificado de ingresos y retenciones reemplaza la declaración.

**Topes en pesos de 2026:** 1.400 UVT = **$73.324.000**; 4.500 UVT = **$235.683.000**.

**Ejemplo.** Ingresos de $70.000.000, patrimonio de $230.000.000, no responsable de IVA, consumos con tarjeta de $60.000.000: cumple las tres pruebas y **no declara**.

**Ojo:** los topes cambian cada año con la UVT.

Para su caso concreto, consulte a un contador.""",
"ET-592", 2026, art="ET arts. 592, 593, 594 y 594-3",
computos=[uvt(1400, 2026), uvt(4500, 2026), 70000000, 230000000, 60000000])

add("¿Mi cesantía está exenta de renta?",
"""**Depende de su ingreso mensual promedio de los últimos seis meses.**

El numeral 4 del art. 206 del ET:
- si el promedio **no excede 350 UVT**: cesantía e intereses **exentos**;
- si lo excede: aplica una **tabla de parte no gravada** (90%, 80%, 60%, 40%, 20% y 0% según el rango, de 350 a 650 UVT).

**En pesos de 2026:** 350 UVT = **$18.331.000** de ingreso mensual promedio.

**Ejemplo con cesantía de $20.000.000:**

| Promedio mensual | Parte no gravada | Gravado |
|---|---|---|
| $15.000.000 (bajo 350 UVT) | $20.000.000 | $0 |
| 450 UVT (rango 410 a 470 UVT) | $16.000.000 (80%) | $4.000.000 |

**Y un límite adicional:** el parágrafo 2 prohíbe aplicar el **25% del numeral 10** sobre las cesantías, así que no hay doble beneficio.

**Ojo:** el promedio se mide en los **seis últimos meses de vinculación**, no con el salario del mes de pago.

Para su caso concreto, consulte a un contador.""",
"ET-206", 2026, computos=[uvt(350, 2026), pct(20000000, 80), pct(20000000, 20), 450])

add("¿Cuándo se causa el IVA de lo que vendo?",
"""**Depende del tipo de operación.** El art. 429 del ET fija cuatro momentos distintos:

- **ventas (literal a):** en la **fecha de emisión de la factura** o documento equivalente; a falta de estos, en la **entrega**. Aplica aunque haya reserva de dominio, pacto de retroventa o condición resolutoria.
- **retiros (literal b):** en la **fecha del retiro** de los bienes del literal b) del art. 421.
- **servicios (literal c):** en la fecha de la factura, **o** en la de terminación del servicio, **o** en la del pago o abono en cuenta, **la que fuere anterior**.
- **importaciones (literal d):** al tiempo de la **nacionalización**, y se liquida y paga junto con los derechos de aduana.

**Y hay reglas especiales que desplazan la general:**
- **telefonía:** en el momento del **pago** (art. 432);
- **seguros:** cuando la compañía conoce la emisión de la póliza en su sede principal (art. 433);
- **transporte internacional de pasajeros:** con la expedición de la orden de cambio o el conocimiento del tiquete (art. 431).

**Ejemplo.** Venta facturada el 5 de marzo y pagada en abril: se causa en **marzo**. Servicio terminado en febrero, facturado en marzo y pagado en abril: se causa en **febrero**.

Para su caso concreto, consulte a un contador.""",
"ET-429", 2026, art="ET arts. 429, 431, 432 y 433")

add("¿Quién está obligado a retenerme si me pagan?",
"""**Depende de quién le pague y por qué concepto.**

El art. 368 del ET define al agente por **dos elementos acumulativos**: que **intervenga** en la operación y que exista **disposición legal expresa** que lo obligue a retener.

**Casos concretos que sí están en el Estatuto:**
- **entidades estatales** (art. 437-2, numeral 1): retienen IVA;
- **grandes contribuyentes**, sean o no responsables de IVA (art. 437-2, numeral 2);
- **emisoras de tarjetas** y entidades adquirentes o pagadoras (art. 437-2, numeral 5);
- **personas naturales comerciantes** con patrimonio o ingresos superiores a **30.000 UVT** el año anterior (art. 368-2), sobre los conceptos de los arts. 392, 395 y 401;
- **la Bolsa**, en comisiones por transacciones bursátiles (art. 393);
- **la siderúrgica**, en chatarra (art. 437-4), y la **tabacalera**, en tabaco (art. 437-5);
- **la Aerocivil**, en venta de aerodinos (art. 437-2, numeral 6).

**Y hay pagos que no están sujetos:** los del art. 369 y los de personas naturales no responsables de IVA por billeteras digitales (art. 401-4).

**Ejemplo.** Un particular que le compra un servicio no retiene: no es agente por esa operación.

Para su caso concreto, consulte a un contador.""",
"ET-368", 2026, art="ET arts. 368, 368-2, 369, 393, 401-4 y 437-2")

add("¿El artículo dice cuál es el salario mínimo?",
"""**No.** Y conviene aclararlo porque muchos topes se confunden con él.

El Estatuto Tributario **no fija el salario mínimo**. Lo que hace el art. 868-1 es **reexpresar en UVT** valores que antiguamente estaban en salarios mínimos, y para eso trae una tabla con columnas de **SMLV**, **valor en pesos** y **número de UVT**.

**Ejemplo del texto consultado:** art. 640-1, primer valor: 200 SMLV, $81.600.000, **4.100 UVT**. Ese $81.600.000 corresponde a 200 salarios mínimos de la época, no a un valor actual.

**Por qué importa.** Desde el art. 868, **todas las cifras tributarias se expresan en UVT**. Por eso un tope que "nació" en salarios mínimos hoy se aplica en UVT, y se convierte a pesos con la UVT del año.

**Error frecuente.** Tomar una cifra histórica en salarios mínimos y multiplicarla por el salario mínimo actual. Eso da un valor equivocado: hay que usar la columna de UVT y la UVT del año del hecho.

**Dónde sí está el salario mínimo:** fuera del Estatuto Tributario, en la normativa laboral y en los decretos que lo fijan cada año.""",
"ET-868-1", 2026, art="ET arts. 640-1, 868 y 868-1")

add("¿El art. 868 me dice cuánto vale la UVT de 2026?",
"""**No.** El art. 868 fija la **metodología**, no el valor.

Lo que dice el artículo:
1. **crea** la UVT como medida de valor para ajustar las cifras tributarias;
2. ordena que se **reajuste anualmente** con la variación del **IPC para ingresos medios** certificado por el DANE, entre el 1 de octubre del año anterior al gravable y la misma fecha del año anterior a este;
3. dispone que el **Director General de la DIAN publique el valor mediante resolución antes del 1 de enero** de cada año;
4. si no lo publica a tiempo, **el contribuyente aplica el aumento autorizado**;
5. fija el **valor base de 2006 en $20.000**.

**El valor concreto de 2026 está en otra norma:** la **Resolución DIAN 000238 de 2025**, que en su artículo 1 fija la UVT de 2026 en **$52.374**.

**Por qué la distinción importa.** Si alguien cita "el art. 868 dice que la UVT de 2026 es $52.374", está mezclando dos normas distintas. El art. 868 habilita y ordena; la resolución fija la cifra.

**Ejemplo de uso correcto:** "según el art. 868 del ET y la Resolución DIAN 000238 de 2025, la UVT de 2026 es de $52.374".""",
"ET-868", 2026, art="ET art. 868 y Resolución DIAN 000238 de 2025")

add("¿Cuál es la sanción por no declarar renta?",
"""**No está en el material que se me entregó.**

La fuente consultada cubre IVA, retención en la fuente, renta de personas naturales y UVT. Las **sanciones** por incumplimiento están en otro título del Estatuto (el Libro Quinto), y de ese bloque solo llegaron referencias indirectas:

- el art. 336-1 remite a la sanción del **literal d) del numeral 1 del art. 651** por incumplir una obligación informativa;
- el art. 377 menciona **intereses de mora** por consignar tarde la retención, calculados conforme al **art. 634**;
- el art. 370 señala que las sanciones por no retener son de exclusiva responsabilidad del agente.

**Pero el régimen sancionatorio como tal —incluida la sanción por no declarar— no forma parte de los artículos entregados.**

**Qué puedo decirle con certeza:** la obligación de declarar no depende de que resulte saldo a pagar (art. 592), así que no declarar por "no me salía impuesto" es una infracción.

**Qué no puedo decirle:** el porcentaje ni la base de la sanción, porque no están en la fuente.

La versión oficial del régimen sancionatorio está en el texto vigente del Estatuto.

Para su caso concreto, consulte a un contador.""",
"ET-592", 2026, art="ET arts. 370, 377, 592, 634, 651")

add("¿Cuál es la tarifa de renta de una sociedad colombiana?",
"""**No está en el material que se me entregó.**

El art. 242 del ET hace referencia al **art. 240** para los dividendos provenientes de utilidades gravadas ("estarán sujetos a la tarifa señalada en el artículo 240"), pero **el texto del art. 240 no forma parte de los artículos entregados**.

**Qué sí puedo decirle, con base en la fuente:**
1. los dividendos de la **segunda subcédula** (utilidades gravadas) tributan a la tarifa del art. 240 (art. 242);
2. los de la **primera subcédula** (no constitutivos de renta) tributan a la tarifa del art. 241 (art. 242 y 343);
3. los dividendos recibidos de **sociedades extranjeras** se someten a esa misma tarifa del art. 240 (art. 242).

**Qué no puedo decirle:** el porcentaje del art. 240, porque no tengo su texto.

**Por qué no lo completo de memoria.** La tarifa de renta de personas jurídicas ha cambiado varias veces por reformas; dar una cifra sin la norma sería el tipo de dato que un verificador descarta.

Para su caso concreto, consulte a un contador.""",
"ET-242", 2026, art="ET arts. 240, 241, 242 y 343")

add("¿La retención en la fuente es un impuesto que yo pago?",
"""**No es un impuesto distinto: es un pago anticipado del impuesto de renta.**

El art. 367 del ET: la retención tiene por objeto **conseguir en forma gradual que el impuesto se recaude en lo posible dentro del mismo ejercicio gravable en que se cause**.

Y el art. 373 lo confirma en la práctica: en la liquidación privada los contribuyentes **deducen del total del impuesto el valor que les fue retenido**.

**Ejemplo.**
1. Impuesto de renta determinado: $12.000.000
2. Retenciones del año: $4.500.000
3. Saldo a pagar: **$7.500.000**

Si las retenciones superan el impuesto, resulta **saldo a favor**.

**Dos matices importantes:**
1. para **quien retiene**, no es un costo: es una suma que recauda por cuenta del Estado y debe consignar (art. 376);
2. para **quien la soporta**, no es un impuesto adicional: se imputa contra su impuesto de renta.

**Excepción conceptual:** la retención de **IVA** (art. 437-1) funciona distinto: se imputa contra el IVA a cargo, como menor saldo a pagar o mayor saldo a favor (art. 484-1).

Para su caso concreto, consulte a un contador.""",
"ET-367", 2026, art="ET arts. 367, 373, 376, 437-1 y 484-1",
computos=[12000000 - 4500000])

add("¿La venta de un apartamento usado paga IVA?",
"""**Depende de si es un activo fijo y de si cae en las excepciones del parágrafo 1 del art. 420.**

Ese parágrafo dice que el impuesto **no se aplica a las ventas de activos fijos**, **salvo** que se trate de las excepciones previstas para:

- **bienes inmuebles de uso residencial**;
- **automotores** y demás activos fijos que se vendan habitualmente a nombre y por cuenta de terceros;
- **aerodinos**.

**Cómo se lee.** Un apartamento que usted usó como vivienda es un activo fijo, y los inmuebles de uso residencial aparecen expresamente en la lista de excepciones. Esa redacción es la que genera la duda, y el texto no la resuelve con una frase explícita.

**Advertencia honesta:** si la excepción de "inmuebles de uso residencial" cubre toda venta de vivienda o solo la que se hace habitualmente por cuenta de terceros, **es una interpretación**, no una frase literal del artículo. La lectura más extendida limita la excepción al caso de la venta habitual por cuenta de terceros (el intermediario inmobiliario), pero conviene confirmarlo.

**Lo que sí es seguro:** hay **retención del 1%** sobre la enajenación de activos fijos de personas naturales (art. 398), que se paga antes de la escritura ante notario.

Para su caso concreto, consulte a un contador.""",
"ET-420", 2026, art="ET arts. 398 y 420")
