# -*- coding: utf-8 -*-
"""Lote 19: UVT - umbrales comparados por ano (24 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Cuánto cambió en pesos el tope de 16 UVT para salud entre 2024 y 2026?",
f"""Cambió **$115.000** en dos años.

**El tope del art. 387 del ET:** los pagos por salud que el trabajador puede disminuir de su base de retención **no pueden superar 16 UVT mensuales**.

**El mismo tope en cada año:**

| Año | UVT | 16 UVT |
|---|---|---|
| 2024 | $47.065 | **${uvt(16, 2024).s}** |
| 2025 | $49.799 | **${uvt(16, 2025).s}** |
| 2026 | $52.374 | **${uvt(16, 2026).s}** |

**El cálculo de 2026:** {conv(16)}

**Diferencia 2024 a 2026:** ${money(uvt(16, 2026).pesos - uvt(16, 2024).pesos)}

**Por qué cambia.** El art. 868 del ET reajusta la UVT cada año con el IPC de ingresos medios. El tope en UVT es el mismo; su equivalente en pesos no.

**Consecuencia práctica.** Una persona que en 2024 llegaba justo al tope con $752.000 de pagos de salud, en 2026 tiene margen hasta ${uvt(16, 2026).s}.""",
"ET-387", 2026, computos=[uvt(16, 2024), uvt(16, 2025), uvt(16, 2026),
                          uvt(16, 2026).pesos - uvt(16, 2024).pesos, 752000])

add("¿Cuánto es el tope de 32 UVT para dependientes en la retención, en cada año?",
f"""En 2026 equivale a **${uvt(32, 2026).s}** mensuales.

**El tope del art. 387 del ET:** la deducción mensual por dependientes es de hasta el **10% de los ingresos brutos** del mes, con un **máximo de 32 UVT mensuales**.

**Comparación:**

| Año | UVT | 32 UVT |
|---|---|---|
| 2024 | $47.065 | **${uvt(32, 2024).s}** |
| 2025 | $49.799 | **${uvt(32, 2025).s}** |
| 2026 | $52.374 | **${uvt(32, 2026).s}** |

**El cálculo de 2026:** {conv(32)}

**Cómo operan los dos límites.** Con ingresos de $50.000.000 mensuales:

1. 10% = $5.000.000
2. Tope en UVT = ${uvt(32, 2026).s}
3. Se toma el menor: **${uvt(32, 2026).s}**

Con ingresos de $10.000.000:

1. 10% = $1.000.000
2. Tope = ${uvt(32, 2026).s}
3. Se toma el menor: **$1.000.000** (aquí manda el 10%)

**Ojo:** este tope es de la **retención mensual**. En la declaración anual la deducción es de **72 UVT por dependiente**, hasta 4 (art. 336).""",
"ET-387", 2026, art="ET arts. 336 y 387",
computos=[uvt(32, 2024), uvt(32, 2025), uvt(32, 2026),
          50000000, 10000000, pct(50000000, 10), pct(10000000, 10)])

add("¿El umbral de 41 UVT para alimentación cuánto es en pesos de 2026?",
f"""**${uvt(41, 2026).s}** mensuales.

**La regla del art. 387-1 del ET:** cuando los pagos en el mes en beneficio del trabajador o su familia por alimentación **excedan 41 UVT**, el exceso constituye **ingreso tributario del trabajador**, sometido a retención por ingresos laborales.

**El cálculo de 2026:** {conv(41)}

**Ejemplo.** Alimentación de $2.500.000 en el mes:

1. Umbral: ${uvt(41, 2026).s}
2. Exceso: $2.500.000 − ${uvt(41, 2026).s} = **${money(2500000 - uvt(41, 2026).pesos)}**
3. Ese exceso entra como ingreso laboral del trabajador

**Y el otro umbral del mismo artículo:** los pagos **no constituyen ingreso** para el trabajador si su **salario no excede 310 UVT** ({conv(310)}).

**Comparación del umbral de 41 UVT:**

| Año | 41 UVT |
|---|---|
| 2024 | **${uvt(41, 2024).s}** |
| 2025 | **${uvt(41, 2025).s}** |
| 2026 | **${uvt(41, 2026).s}** |

**Ojo con los dos umbrales.** Uno mide el **salario** (310 UVT) y el otro el **pago mensual de alimentación** (41 UVT). Ambos deben cumplirse para que no haya ingreso.""",
"ET-387-1", 2026, computos=[uvt(41, 2024), uvt(41, 2025), uvt(41, 2026),
                              uvt(310, 2026), 2500000, 2500000 - uvt(41, 2026).pesos])

add("¿Cuánto es el tope de 310 UVT de salario para la alimentación exenta?",
f"""**${uvt(310, 2026).s}** mensuales de salario.

**La regla del art. 387-1 del ET:** los pagos por alimentación a favor de terceros no constituyen ingreso para el trabajador **siempre que el salario del trabajador beneficiado no exceda de 310 UVT**.

**El cálculo de 2026:** {conv(310)}

**Ejemplo.** Trabajador con salario de $15.000.000:

1. Umbral: ${uvt(310, 2026).s}
2. $15.000.000 está por debajo
3. La alimentación no constituye ingreso, salvo el exceso sobre 41 UVT

**Y con salario de $20.000.000:**

1. Supera el umbral de ${uvt(310, 2026).s}
2. La exención de la alimentación **no aplica**
3. El pago se trata como ingreso del trabajador

**Comparación:**

| Año | 310 UVT |
|---|---|
| 2024 | **${uvt(310, 2024).s}** |
| 2025 | **${uvt(310, 2025).s}** |
| 2026 | **${uvt(310, 2026).s}** |

**Ojo:** el umbral se mide con el **salario del trabajador**, no con el valor de la alimentación. Son dos pruebas distintas (310 UVT para el salario, 41 UVT para el pago).""",
"ET-387-1", 2026, computos=[uvt(310, 2024), uvt(310, 2025), uvt(310, 2026),
                              15000000, 20000000])

add("¿Cuánto valen 144 UVT, el tope de dependientes con dos hijos?",
f"""**${uvt(144, 2026).s}**.

**De dónde sale.** El numeral 3 del art. 336 del ET permite deducir **72 UVT por dependiente, hasta 4**. Con dos dependientes: 72 × 2 = **144 UVT**.

**El cálculo:** {conv(144)}

**Y con el máximo de 4 dependientes:** 288 UVT = {conv(288)}

**Cómo se arma:**

| Dependientes | UVT | 2026 |
|---|---|---|
| 1 | 72 | ${uvt(72, 2026).s} |
| 2 | 144 | ${uvt(144, 2026).s} |
| 3 | 216 | ${uvt(216, 2026).s} |
| 4 | 288 | ${uvt(288, 2026).s} |

**La característica clave:** esta deducción es **adicional** al límite del 40%/1.340 UVT. No compite con él.

**Comparación de 144 UVT por año:**

| Año | 144 UVT |
|---|---|
| 2024 | **${uvt(144, 2024).s}** |
| 2025 | **${uvt(144, 2025).s}** |
| 2026 | **${uvt(144, 2026).s}** |

**Ojo:** el tope de 4 es un número de **personas**, no un valor en UVT.""",
"ET-336", 2026, computos=[uvt(72, 2026), uvt(144, 2024), uvt(144, 2025),
                          uvt(144, 2026), uvt(216, 2026), uvt(288, 2026), 144, 216, 288])

add("Si el tope es de 288 UVT con cuatro dependientes, ¿cuánto es en pesos?",
f"""**${uvt(288, 2026).s}** de deducción adicional.

**El cálculo:** {conv(288)}

**De dónde viene.** El art. 336 del ET, numeral 3: **72 UVT por dependiente, hasta un máximo de cuatro (4) dependientes**, en adición al límite del 40%/1.340 UVT.

**Ejemplo completo.** Ingresos de $200.000.000, sin no constitutivos, con cuatro dependientes:

1. Tope del 40%: $80.000.000
2. Tope en UVT: {conv(1340)}
3. Límite aplicable: **$70.181.000**
4. Renta tras el límite: $200.000.000 − $70.181.000 = $129.819.000
5. Deducción por dependientes: **${uvt(288, 2026).s}**
6. Renta líquida: **${money(129819000 - uvt(288, 2026).pesos)}**

**Fíjese en el paso 5:** la deducción se resta **después** de aplicar el límite, no dentro de él.

**Comparación por año:**

| Año | 288 UVT |
|---|---|
| 2024 | **${uvt(288, 2024).s}** |
| 2025 | **${uvt(288, 2025).s}** |
| 2026 | **${uvt(288, 2026).s}** |

**Ojo:** los dependientes deben cumplir la definición del parágrafo 2 del art. 387.""",
"ET-336", 2026, art="ET arts. 336 y 387",
computos=[uvt(288, 2024), uvt(288, 2025), uvt(288, 2026), uvt(1340, 2026),
          200000000, pct(200000000, 40), 129819000,
          129819000 - uvt(288, 2026).pesos, 288])

add("¿Cuánto son 100 UVT y cómo se aplica el redondeo?",
f"""**${uvt(100, 2026).s}**.

**El cálculo:** {conv(100)}

**El detalle del redondeo.** El art. 868 del ET aplica tres tramos, y el criterio es el **resultado en pesos**:

| Resultado | Regla |
|---|---|
| Hasta $100 | entero más próximo |
| Entre $100 y $10.000 | múltiplo de 100 |
| Más de $10.000 | múltiplo de 1.000 |

Con 100 UVT: 100 × $52.374 = $5.237.400. Como **pasa de $10.000**, va al múltiplo de **mil**: **${uvt(100, 2026).s}**.

**El error frecuente.** Ver "100 UVT" y pensar que corresponde al tramo del múltiplo de 100, porque 100 es una cifra pequeña. No: el tramo se decide por el **producto**, no por la cifra en UVT.

**Comparación:**

| Año | 100 UVT |
|---|---|
| 2024 | **${uvt(100, 2024).s}** |
| 2025 | **${uvt(100, 2025).s}** |
| 2026 | **${uvt(100, 2026).s}** |

**Ojo:** el valor crudo de 2026 es ${money(uvt(100, 2026).raw)}, que se aproxima a ${uvt(100, 2026).s}.""",
"ET-868", 2026, computos=[uvt(100, 2024), uvt(100, 2025), uvt(100, 2026)])

add("¿Cuánto son 1.500 UVT y en qué casos se usa esa cifra?",
f"""**${uvt(1500, 2026).s}**.

**El cálculo:** {conv(1500)}

**Dónde aparece la cifra 1.500 UVT en la fuente.** El art. 868-1 trae una tabla de valores reexpresados en UVT. En el texto consultado aparecen filas con 1.500, 3.400, 4.000 y 60.000 UVT, correspondientes a distintas normas.

**Ejemplo de una fila del art. 868-1:** el art. 640-1, primer valor, aparece con **200 SMLV**, $81.600.000 y **4.100 UVT**. Ese es el tipo de conversión que hace la tabla.

**Por qué importa.** Una norma antigua expresada en salarios mínimos hoy se aplica en UVT, y se convierte a pesos con la UVT del año.

**Comparación de 1.500 UVT:**

| Año | 1.500 UVT |
|---|---|
| 2024 | **${uvt(1500, 2024).s}** |
| 2025 | **${uvt(1500, 2025).s}** |
| 2026 | **${uvt(1500, 2026).s}** |

**Ojo:** el art. 868-1 en la fuente consultada trae la tabla **parcialmente**. Para una fila específica hay que ir a la versión completa.""",
"ET-868-1", 2026, art="ET arts. 640-1, 868 y 868-1",
computos=[uvt(1500, 2024), uvt(1500, 2025), uvt(1500, 2026), 1500, 3400, 4000, 60000])

add("¿Cuánto son 3.400 UVT y de dónde sale esa cifra?",
f"""**${uvt(3400, 2026).s}**.

**El cálculo:** {conv(3400)}

**De dónde sale.** El art. 868-1 del ET incluye, en la tabla de valores reexpresados en UVT, filas con **3.400 UVT** correspondientes a normas que antes estaban en salarios mínimos.

**Ejemplo de la lógica de la tabla.** Una norma que decía "N salarios mínimos" hoy se lee con la columna de UVT, y se convierte a pesos con la UVT del año del hecho.

**Comparación:**

| Año | 3.400 UVT |
|---|---|
| 2024 | **${uvt(3400, 2024).s}** |
| 2025 | **${uvt(3400, 2025).s}** |
| 2026 | **${uvt(3400, 2026).s}** |

**Ojo con el error de método.** No se toma el número de salarios mínimos y se multiplica por el salario mínimo **actual**: eso da un valor equivocado. Se usa la columna de **UVT** y la UVT del año.

**Y con la tabla incompleta.** El art. 868-1 en la fuente consultada trae la tabla parcialmente; para identificar a qué norma corresponde cada fila, hay que ir a la versión oficial.""",
"ET-868-1", 2026, art="ET arts. 868 y 868-1",
computos=[uvt(3400, 2024), uvt(3400, 2025), uvt(3400, 2026), 3400])

add("¿Un mismo tope en UVT vale lo mismo en 2024 que en 2026?",
"""**En UVT sí; en pesos no.**

**El tope en UVT no cambia.** Una norma que dice "1.400 UVT" sigue diciendo 1.400 UVT en 2024, 2025 y 2026. El texto legal no se modifica.

**El equivalente en pesos sí cambia**, porque la UVT se reajusta con el IPC de ingresos medios (art. 868).

**Ejemplo con el tope de ingresos para no declarar (art. 592):**

| Año | UVT | 1.400 UVT |
|---|---|---|
| 2024 | $47.065 | **""" + conv(1400) + """** |
| 2025 | $49.799 | **""" + conv(1400) + """** |
| 2026 | $52.374 | **""" + conv(1400) + f"""** |

**El efecto práctico.** Una persona con ingresos de $70.000.000:

- en **2024** superaba el tope ($65.891.000) y debía declarar;
- en **2026** está por debajo ($73.324.000) y no declara.

**La misma persona, el mismo ingreso, distinto resultado.** Eso muestra por qué el año es parte del dato.

**Ojo:** el tope de **patrimonio** (4.500 UVT) tiene el mismo comportamiento: {conv(4500)} en 2026.

**Conclusión:** cuando cite un tope, diga el año. Cuando cite un monto en pesos sin año, la cifra está incompleta.""",
"ET-592", 2026, art="ET arts. 592 y 868",
computos=[uvt(1400, 2024), uvt(1400, 2025), uvt(1400, 2026),
          uvt(4500, 2026), 70000000])

add("¿Cuánto son 4.000 UVT y en qué contexto aparecen?",
f"""**${uvt(4000, 2026).s}**.

**El cálculo:** {conv(4000)}

**Dónde aparece.** El art. 868-1 del ET incluye filas con **4.000 UVT** en su tabla de valores reexpresados, correspondientes a normas que antes estaban en salarios mínimos.

**Cómo se usa la tabla.** Se ubica la norma, se toma la columna de UVT y se convierte con la UVT del año del hecho.

**Comparación:**

| Año | 4.000 UVT |
|---|---|
| 2024 | **${uvt(4000, 2024).s}** |
| 2025 | **${uvt(4000, 2025).s}** |
| 2026 | **${uvt(4000, 2026).s}** |

**Ejemplo de conversión con otra fila.** El art. 640-1, primer valor, aparece con 200 SMLV, $81.600.000 y **4.100 UVT**. Es el tipo de fila que trae la tabla.

**Ojo:** no confunda la columna de **salarios mínimos** con la de **UVT**. La primera es histórica; la segunda es la que se aplica hoy.

**Y con la exactitud.** El art. 868-1 en la fuente consultada está incompleto; para una fila específica, verifique la versión oficial.""",
"ET-868-1", 2026, art="ET arts. 640-1, 868 y 868-1",
computos=[uvt(4000, 2024), uvt(4000, 2025), uvt(4000, 2026), 4000])

add("¿Cuánto son 60.000 UVT y qué norma usa esa cifra?",
f"""**${uvt(60000, 2026).s}**.

**El cálculo:** {conv(60000)}

**Dónde aparece.** El art. 868-1 del ET incluye en su tabla de valores reexpresados una fila con **60.000 UVT**, correspondiente a una norma que antes estaba expresada en salarios mínimos.

**Comparación:**

| Año | 60.000 UVT |
|---|---|
| 2024 | **${uvt(60000, 2024).s}** |
| 2025 | **${uvt(60000, 2025).s}** |
| 2026 | **${uvt(60000, 2026).s}** |

**Un contraste útil.** El umbral de 30.000 UVT del art. 368-2 (personas naturales comerciantes que deben retener) equivale a {conv(30000)} en 2026. El de 60.000 UVT del art. 868-1 es el doble.

**Ojo con la diferencia de origen.** El 30.000 UVT del art. 368-2 está **expresado directamente en UVT** en la ley. El 60.000 UVT del art. 868-1 es una **reexpresión** de una norma que estaba en salarios mínimos.

**Y con la tabla incompleta.** Para saber a qué norma corresponde cada fila del art. 868-1, hay que ir a la versión oficial: la fuente consultada trae la tabla parcialmente.""",
"ET-868-1", 2026, art="ET arts. 368-2, 868 y 868-1",
computos=[uvt(60000, 2024), uvt(60000, 2025), uvt(60000, 2026),
          uvt(30000, 2026), 60000])

add("¿El tope de 1.400 UVT de ingresos y el de 1.400 UVT de consumos son el mismo?",
"""**No: son dos topes distintos, aunque tengan la misma cifra.**

**El de ingresos (art. 592, numeral 1):** para no estar obligado a declarar, los ingresos brutos deben ser **inferiores a 1.400 UVT**.

**El de consumos (art. 594-3):** para no estar obligado, los **consumos con tarjeta de crédito**, el **total de compras y consumos** y las **consignaciones bancarias** deben **no exceder 1.400 UVT**, cada uno.

**En pesos de 2026, los dos valen lo mismo:** """ + conv(1400) + """

**Pero miden cosas distintas:**

| Tope | Qué mide |
|---|---|
| Art. 592 | Ingresos **brutos** del año |
| Art. 594-3 | Consumos, compras y consignaciones |

**Ejemplo.** Persona con ingresos de $50.000.000 (bajo el tope) y compras con tarjeta por $90.000.000:

1. Cumple el tope de ingresos ✓
2. Supera el tope de consumos ✗
3. **Queda obligada a declarar**

**Ojo:** el art. 594-3 dice "sin perjuicio de lo dispuesto en el art. 592": son requisitos **acumulativos**, no alternativos.

**Y con la coincidencia numérica.** Que ambos sean 1.400 UVT es casualidad del legislador; no implica que sea el mismo concepto.""",
"ET-592", 2026, art="ET arts. 592 y 594-3",
computos=[uvt(1400, 2026), 50000000, 90000000])

add("¿Cuánto son 200 UVT y para qué sirve esa cifra?",
f"""**${uvt(200, 2026).s}**.

**El cálculo:** {conv(200)}

**Un uso concreto en la fuente.** El art. 868-1 menciona una fila con **200 SMLV**, $81.600.000 y **4.100 UVT** (art. 640-1, primer valor). Ese "200" es de **salarios mínimos**, no de UVT: son conceptos distintos y no se deben mezclar.

**Otro uso.** El art. 387-1 no usa 200 UVT, pero sí umbrales cercanos: **310 UVT** de salario ({conv(310)}) y **41 UVT** de pago mensual ({conv(41)}).

**Comparación de 200 UVT:**

| Año | 200 UVT |
|---|---|
| 2024 | **${uvt(200, 2024).s}** |
| 2025 | **${uvt(200, 2025).s}** |
| 2026 | **${uvt(200, 2026).s}** |

**El error a evitar.** Ver "200" en una norma antigua y suponer que son 200 UVT. Hay que mirar la columna: si dice SMLV, es salario mínimo; si dice UVT, es UVT.

**Ojo con la conversión.** 200 SMLV de la época equivalían a $81.600.000, y eso se reexpresó como **4.100 UVT**, no como 200 UVT.""",
"ET-868-1", 2026, art="ET arts. 640-1, 868 y 868-1",
computos=[uvt(200, 2024), uvt(200, 2025), uvt(200, 2026),
          uvt(310, 2026), uvt(41, 2026), 4100])

add("¿Cuánto vale la UVT si la comparo con el salario mínimo?",
"""**La fuente consultada no trae el salario mínimo**, así que no puedo hacer esa comparación con datos.

**Lo que sí sé:**
- la UVT de 2026 es **$52.374** (Resolución DIAN 000238 de 2025);
- el art. 868 fija el **valor base de 2006 en $20.000**;
- el art. 868-1 reexpresa en UVT valores que antes estaban en **salarios mínimos**, con columnas de SMLV, pesos y UVT.

**Ejemplo de fila del art. 868-1.** Art. 640-1, primer valor: **200 SMLV**, $81.600.000, **4.100 UVT**. De ahí se deduce que el salario mínimo de esa época era $408.000 ($81.600.000 ÷ 200).

**Qué implica.** La relación entre UVT y salario mínimo **no es fija**: ambas se reajustan con criterios distintos (IPC de ingresos medios para la UVT; negociación y productividad para el salario mínimo).

**Por eso el legislador migró a UVT.** El art. 868 del ET dispone que **todas las cifras tributarias se expresan en UVT**, para desligarlas del salario mínimo.

**Ojo:** si alguien le da un tope "en salarios mínimos", pídale la conversión a UVT. Es la unidad vigente.""",
"ET-868", 2026, art="ET arts. 640-1, 868 y 868-1",
computos=[4100, 81600000, 200, 408000])

add("Recibí dividendos de $55.000.000. ¿Me retienen en 2024 y en 2026?",
f"""En 2024: **${uvt(1090, 2024).s}**. En 2026: **${uvt(1090, 2026).s}**.

**El cálculo de 2026:** {conv(1090)}

**Para qué sirve ese umbral.** El parágrafo del art. 242 del ET fija la tabla de retención sobre dividendos:
- de 0 a **1.090 UVT**: tarifa marginal **0%**;
- más de 1.090 UVT: **15%** sobre el exceso.

**Comparación:**

| Año | 1.090 UVT |
|---|---|
| 2024 | **${uvt(1090, 2024).s}** |
| 2025 | **${uvt(1090, 2025).s}** |
| 2026 | **${uvt(1090, 2026).s}** |

**El efecto práctico.** Un dividendo de $60.000.000:

- en **2024** superaba el umbral ($51.301.000) y generaba retención;
- en **2026** también lo supera ($57.088.000), pero por menos margen.

Y un dividendo de $55.000.000:

- en **2024** superaba el umbral → retención;
- en **2026** está por debajo → **sin retención**.

**Ojo:** la tabla opera en UVT, así que el cálculo exacto de la retención se hace en UVT y se convierte al final.""",
"ET-242", 2026, computos=[uvt(1090, 2024), uvt(1090, 2025), uvt(1090, 2026),
                          60000000, 55000000])

add("Me indemnizaron en 2025 y mi salario era $10.500.000. ¿Me aplican el 20%?",
f"""En 2025: **${uvt(204, 2025).s}**. En 2026: **${uvt(204, 2026).s}**.

**El cálculo de 2026:** {conv(204)}

**Para qué sirve.** El art. 401-3 del ET grava con **20%** las indemnizaciones laborales para trabajadores que devenguen ingresos **superiores a 204 UVT**.

**Comparación:**

| Año | 204 UVT |
|---|---|
| 2024 | **${uvt(204, 2024).s}** |
| 2025 | **${uvt(204, 2025).s}** |
| 2026 | **${uvt(204, 2026).s}** |

**El efecto del año.** Un trabajador con ingreso mensual de $10.500.000:

- en **2025** superaba el umbral ($10.159.000) → retención del 20% sobre la indemnización;
- en **2026** está por debajo ($10.684.000) → **sin retención del 20%**.

**El mismo salario, distinto resultado**, solo por el reajuste de la UVT.

**Ojo:** la condición se mide por el **ingreso del trabajador**, no por el monto de la indemnización. Y el año que cuenta es el del **pago**.""",
"ET-401-3", 2026, computos=[uvt(204, 2024), uvt(204, 2025), uvt(204, 2026), 10500000])

add("Un colocador de chance vende $250.000 diarios. ¿Le retienen en 2024 y en 2026?",
f"""En 2024: **${uvt(5, 2024).s}**. En 2026: **${uvt(5, 2026).s}**.

**El cálculo de 2026:** {conv(5)}

**Para qué sirve.** El art. 401-1 del ET: la retención del **3%** sobre ingresos de **colocadores independientes** de juegos de suerte y azar solo se aplica cuando los **ingresos diarios** superan **5 UVT**.

**Comparación:**

| Año | 5 UVT |
|---|---|
| 2024 | **${uvt(5, 2024).s}** |
| 2025 | **${uvt(5, 2025).s}** |
| 2026 | **${uvt(5, 2026).s}** |

**El detalle del redondeo.** El valor crudo de 2026 es ${money(uvt(5, 2026).raw)}, que **pasa de $10.000** y por eso se aproxima al múltiplo de **mil**. No al de cien, aunque 5 UVT parezcan una cifra pequeña.

**El efecto práctico.** Un colocador con ventas diarias de $250.000:

- en **2024** superaba el umbral ($235.000) → retención;
- en **2026** no lo supera ($262.000) → **sin retención**.

**Ojo:** el umbral es **diario**. Se evalúa cada día, no el promedio del mes.""",
"ET-401-1", 2026, computos=[uvt(5, 2024), uvt(5, 2025), uvt(5, 2026), 250000])

add("¿Cuánto son 48 UVT en 2025 si el premio fue de $2.400.000?",
f"""En 2025, 48 UVT equivalían a **${uvt(48, 2025).s}**. El premio de $2.400.000 **sí supera** ese umbral, así que había retención.

**El cálculo de 2025:** {conv(48, 2025)}

**Y en 2026:** {conv(48)}

**El efecto del año, con el mismo premio:**

| Año | Umbral | Premio $2.400.000 | ¿Retención? |
|---|---|---|---|
| 2024 | ${uvt(48, 2024).s} | supera | **Sí** |
| 2025 | ${uvt(48, 2025).s} | supera | **Sí** |
| 2026 | ${uvt(48, 2026).s} | no supera | **No** |

**Fíjese en 2026.** El umbral subió a ${uvt(48, 2026).s}, y el premio de $2.400.000 quedó **por debajo**. El mismo premio deja de estar sujeto a retención.

**La regla del art. 404-1:** la retención se efectúa cuando el pago **sea superior a 48 UVT**. "Superior a", no "igual o superior".

**Ojo:** para el premio de 2025, la retención sería del **10%** (art. 415, ganancia ocasional): $240.000.

**Y con el año:** siempre se usa la UVT del año del **pago**, no la del año del sorteo.""",
"ET-404-1", 2026, art="ET arts. 404-1 y 415",
computos=[uvt(48, 2024), uvt(48, 2025), uvt(48, 2026), 2400000, pct(2400000, 10)])

add("¿Cuánto son 350 UVT en 2024 si mi promedio mensual era $17.000.000?",
f"""En 2024, 350 UVT equivalían a **${uvt(350, 2024).s}**. Su promedio de $17.000.000 **superaba** ese tope, así que la cesantía no estaba exenta por completo.

**El cálculo de 2024:** {conv(350, 2024)}

**El rango en 2024** (tabla del numeral 4 del art. 206). Con $17.000.000 mensuales:

1. En UVT de 2024: $17.000.000 ÷ $47.065 ≈ **361 UVT**
2. Cae entre 350 y 410 UVT
3. Parte no gravada: **90%**

**Y en 2026, con el mismo salario:**

1. Umbral: {conv(350)}
2. $17.000.000 está **por debajo** de ${uvt(350, 2026).s}
3. Cesantía **exenta en su totalidad**

**El contraste:**

| Año | Tope 350 UVT | Promedio $17.000.000 | Resultado |
|---|---|---|---|
| 2024 | ${uvt(350, 2024).s} | supera | 90% no gravado |
| 2025 | ${uvt(350, 2025).s} | no supera | exento |
| 2026 | ${uvt(350, 2026).s} | no supera | exento |

**Ojo:** el promedio se mide en los **seis últimos meses de vinculación**. Si el retiro fue en 2024, aplica la UVT de 2024.""",
"ET-206", 2026, computos=[uvt(350, 2024), uvt(350, 2025), uvt(350, 2026), 17000000, 361])

add("Me pensionaron en 2025 con $50.000.000 mensuales. ¿Toda la pensión queda exenta?",
f"""En 2025, el umbral de pensión exenta era **${uvt(1000, 2025).s}** mensuales.

**El cálculo de 2025:** {conv(1000, 2025)}

**El cálculo de 2026:** {conv(1000)}

**Comparación:**

| Año | 1.000 UVT |
|---|---|
| 2024 | **${uvt(1000, 2024).s}** |
| 2025 | **${uvt(1000, 2025).s}** |
| 2026 | **${uvt(1000, 2026).s}** |

**El efecto con una pensión de $50.000.000 mensuales:**

- en **2025**: está por debajo del umbral ($49.799.000)? No: $50.000.000 lo supera por $201.000 → **hay parte gravada**;
- en **2026**: $50.000.000 está por debajo de $52.374.000 → **exenta**.

**Fíjese en el margen tan estrecho de 2025.** Una pensión apenas por encima del umbral genera una parte gravada pequeña, pero obliga a declarar y a calcular.

**La regla del art. 206, numeral 5:** las pensiones están gravadas **solo en la parte del pago mensual que exceda de 1.000 UVT**.

**Ojo:** el umbral es **mensual**. No se acumulan las 1.000 UVT de cada mes en un cálculo anual.""",
"ET-206", 2026, computos=[uvt(1000, 2024), uvt(1000, 2025), uvt(1000, 2026), 50000000])

add("Facturé $1.600.000.000 en 2025 en mi negocio. ¿Debo retener en 2026?",
f"""En 2025: **${uvt(30000, 2025).s}**. En 2026: **${uvt(30000, 2026).s}**.

**El cálculo de 2026:** {conv(30000)}

**A quién obliga.** El art. 368-2 del ET: las **personas naturales comerciantes** que en el año inmediatamente anterior tuvieran **patrimonio bruto o ingresos brutos superiores a 30.000 UVT** deben practicar retención sobre los pagos de los arts. 392, 395 y 401.

**Comparación:**

| Año | 30.000 UVT |
|---|---|
| 2024 | **${uvt(30000, 2024).s}** |
| 2025 | **${uvt(30000, 2025).s}** |
| 2026 | **${uvt(30000, 2026).s}** |

**El detalle temporal.** Se mira el **año anterior**. Un comerciante que en 2025 superó **${uvt(30000, 2025).s}** debe retener durante **2026**, aunque en 2026 venda menos.

**Y la "o" del artículo.** Basta superar **uno** de los dos: patrimonio **o** ingresos.

**Ejemplo.** Comerciante con ingresos de $1.600.000.000 en 2025:

1. Supera el umbral de ${uvt(30000, 2025).s}
2. Debe retener durante 2026
3. Solo por los conceptos de los arts. 392, 395 y 401""",
"ET-368-2", 2026, computos=[uvt(30000, 2024), uvt(30000, 2025), uvt(30000, 2026), 1600000000])

add("Cerré mi negocio y lo reabrí al lado con otro nombre. ¿Puede la DIAN hacerme responsable de IVA?",
f"""En 2025: **${uvt(3500, 2025).s}**. En 2026: **${uvt(3500, 2026).s}**.

**El cálculo de 2026:** {conv(3500)}

**Qué efecto tiene.** El art. 508-1 del ET permite a la DIAN **reclasificar oficiosamente** a los no responsables en responsables de IVA cuando, entre otras circunstancias, se cambie formalmente de establecimiento pero siga el mismo negocio **y las ventas sean iguales o superen las 3.500 UVT**.

**Comparación:**

| Año | 3.500 UVT |
|---|---|
| 2024 | **${uvt(3500, 2024).s}** |
| 2025 | **${uvt(3500, 2025).s}** |
| 2026 | **${uvt(3500, 2026).s}** |

**Y el efecto temporal.** El art. 508-2: se pasa a ser responsable **desde el inicio del período siguiente** a aquel en que se dejaron de cumplir los requisitos, salvo la excepción del inciso 2 del parágrafo 3 del art. 437.

**Ejemplo.** Negocio que cierra y reabre al lado con otro nombre, con ventas de $190.000.000 en 2026:

1. Supera el umbral de ${uvt(3500, 2026).s}
2. La DIAN puede reclasificarlo
3. Pasa a ser responsable desde el período siguiente

**Ojo:** es una **facultad de control**, no una consecuencia automática.""",
"ET-508-1", 2026, art="ET arts. 437, 508-1 y 508-2",
computos=[uvt(3500, 2024), uvt(3500, 2025), uvt(3500, 2026), 190000000])

add("Gano $200.000.000 al año. ¿Cuánta renta exenta del 25% me cabe en 2025 y en 2026?",
f"""En 2025: **${uvt(790, 2025).s}**. En 2026: **${uvt(790, 2026).s}**.

**El cálculo de 2026:** {conv(790)}

**Para qué sirve.** El numeral 10 del art. 206 del ET: la renta exenta del **25% de los pagos laborales** está **limitada anualmente a 790 UVT**.

**Comparación:**

| Año | 790 UVT |
|---|---|
| 2024 | **${uvt(790, 2024).s}** |
| 2025 | **${uvt(790, 2025).s}** |
| 2026 | **${uvt(790, 2026).s}** |

**Cuándo muerde el tope.** El 25% supera las 790 UVT cuando los pagos laborales superan:

- en **2025**: ${uvt(790, 2025).s} ÷ 25% = **${money(uvt(790, 2025).pesos * 4)}**
- en **2026**: ${uvt(790, 2026).s} ÷ 25% = **${money(uvt(790, 2026).pesos * 4)}**

**Ejemplo con salario de $200.000.000:**

1. 25% = $50.000.000
2. Tope 2026 = ${uvt(790, 2026).s}
3. Se toma el menor: **${uvt(790, 2026).s}**

**Ojo:** el tope del 25% no es el único. También aplica el límite del 40%/1.340 UVT del art. 336, y se toma el menor de los dos.""",
"ET-206", 2026, art="ET arts. 206 y 336",
computos=[uvt(790, 2024), uvt(790, 2025), uvt(790, 2026),
          uvt(790, 2025).pesos * 4, uvt(790, 2026).pesos * 4, 200000000,
          pct(200000000, 25)])

add("¿A partir de qué nivel de ingresos el tope de 1.340 UVT reemplaza al 40%?",
f"""En 2025: **${uvt(1340, 2025).s}**. En 2026: **${uvt(1340, 2026).s}**.

**El cálculo de 2026:** {conv(1340)}

**Cuándo se vuelve el límite real.** El art. 336 del ET fija dos topes para las rentas exentas y deducciones: el **40%** del resultado del numeral anterior y **1.340 UVT** anuales.

**El punto de cruce** es donde el 40% iguala al tope:

- en **2025**: ${uvt(1340, 2025).s} ÷ 40% = **${money(uvt(1340, 2025).pesos * 2.5)}**
- en **2026**: ${uvt(1340, 2026).s} ÷ 40% = **${money(uvt(1340, 2026).pesos * 2.5)}**

Por encima de esos ingresos, **manda el tope en UVT**. Por debajo, manda el 40%.

**Ejemplo con ingresos de $300.000.000 en 2026:**

1. 40% = $120.000.000
2. Tope = ${uvt(1340, 2026).s}
3. Se toma el menor: **${uvt(1340, 2026).s}**

**Y con $150.000.000:**

1. 40% = $60.000.000
2. Tope = ${uvt(1340, 2026).s}
3. Se toma el menor: **$60.000.000** (manda el 40%)

**Ojo:** la deducción por dependientes (72 UVT cada uno) va **por encima** de este límite.""",
"ET-336", 2026, computos=[uvt(1340, 2025), uvt(1340, 2026),
                          uvt(1340, 2025).pesos * 2.5, uvt(1340, 2026).pesos * 2.5,
                          300000000, 150000000, pct(300000000, 40), pct(150000000, 40)])

add("Mis compras pasan el tope del 1%. ¿Qué pasa con el exceso?",
f"""**Se pierde.** No hay arrastre al año siguiente.

**El tope.** El numeral 5 del art. 336 del ET permite deducir el **1% del valor de las adquisiciones**, **sin que exceda 240 UVT** en el año gravable. En 2026: {conv(240)}

**Dónde se agota.** El 1% alcanza las 240 UVT cuando las compras superan:

${money(uvt(240, 2026).pesos)} ÷ 1% = **${money(uvt(240, 2026).pesos * 100)}**

**Ejemplo con compras de $2.000.000.000 en 2026:**

1. 1% de las compras: $20.000.000
2. Tope: ${uvt(240, 2026).s}
3. Deducción aplicable: **${uvt(240, 2026).s}**
4. Exceso que se pierde: ${money(pct(2000000000, 1) - uvt(240, 2026).pesos)}

**Lo que sí conviene saber del exceso:**
- no se traslada al año siguiente;
- no puede generar **pérdidas** (el propio numeral 5 lo prohíbe);
- no reduce el límite del 40%/1.340 UVT del numeral 3.

**Ojo con el requisito 5.1.** Si esas compras ya se usaron como **costo** o como **IVA descontable**, no hay deducción del 1% en absoluto, ni siquiera hasta el tope: el beneficio es residual.""",
"ET-336", 2026,
computos=[uvt(240, 2026), uvt(240, 2026).pesos * 100, 2000000000,
          pct(2000000000, 1), pct(2000000000, 1) - uvt(240, 2026).pesos])

add("Tengo 10 máquinas tragamonedas. ¿Cuánto pago de IVA en 2025 y cuánto en 2026?",
f"""En 2025: **${uvt(20, 2025).s}** por máquina. En 2026: **${uvt(20, 2026).s}**.

**El cálculo de 2026:** {conv(20)}

**Para qué sirve.** El art. 420 del ET: en los **juegos localizados tales como maquinitas o tragamonedas**, la base gravable mensual es el valor correspondiente a **veinte (20) UVT**.

**Comparación:**

| Año | 20 UVT | IVA al 19% |
|---|---|---|
| 2024 | ${uvt(20, 2024).s} | ${money(pct(uvt(20, 2024).pesos, 19))} |
| 2025 | ${uvt(20, 2025).s} | ${money(pct(uvt(20, 2025).pesos, 19))} |
| 2026 | ${uvt(20, 2026).s} | ${money(pct(uvt(20, 2026).pesos, 19))} |

**El efecto del reajuste.** Un local con 10 máquinas:

- en **2025**: base $9.959.800, IVA ${money(pct(uvt(20, 2025).pesos * 10, 19))}
- en **2026**: base $10.480.000, IVA ${money(pct(uvt(20, 2026).pesos * 10, 19))}

**Ojo con las otras bases del mismo artículo:** 10 UVT para máquinas en locales de otra actividad principal, 290 UVT para mesas, 3 UVT por silla en bingo.

**Y con la tarifa:** el art. 420 ordena aplicar la **tarifa general** del IVA, que para 2026 es el 19% del art. 468.""",
"ET-420", 2026, art="ET arts. 420 y 468",
computos=[9959800, uvt(20, 2024), uvt(20, 2025), uvt(20, 2026),
          pct(uvt(20, 2024).pesos, 19), pct(uvt(20, 2025).pesos, 19),
          pct(uvt(20, 2026).pesos, 19),
          uvt(20, 2025).pesos * 10, uvt(20, 2026).pesos * 10,
          pct(uvt(20, 2025).pesos * 10, 19), pct(uvt(20, 2026).pesos * 10, 19)])
