# -*- coding: utf-8 -*-
"""Lote 2: IVA - base gravable y calculos (30 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("Vendí a crédito por $12.000.000 pagaderos en seis cuotas. ¿Sobre cuánto liquido el IVA?",
"""Sobre los **$12.000.000 completos**, no sobre cada cuota.

El art. 447 del ET: en la venta y prestación de servicios la base gravable es el **valor total de la operación, sea que se realice de contado o a crédito**.

Es decir, el fraccionamiento del pago no fracciona la base ni el impuesto. El IVA se liquida una vez, sobre el total, y se causa según el art. 429 (en ventas, con la factura).

**Cálculo.**

1. Base: $12.000.000
2. Tarifa general 2026 (art. 468): 19%
3. IVA: $12.000.000 × 0,19 = **$2.280.000**
4. Total factura: $14.280.000

Cada cuota de $2.380.000 ya lleva incorporada su parte del IVA; no se recalcula interés sobre el impuesto salvo el caso del parágrafo del art. 447, que se explica aparte.""",
"ET-447", 2026, computos=[pct(12000000, 19)])

add("Vendo por una pasarela que me cobra una comisión y me la descuenta del pago. ¿La comisión entra en la base del IVA?",
"""**Sí.** La comisión es parte del valor de la operación y no se puede sacar de la base.

El art. 447 del ET incluye expresamente en la base gravable las **comisiones** y demás erogaciones complementarias, **aunque se facturen o convengan por separado** y aunque, consideradas independientemente, no estén sometidas a impuesto.

**Cálculo.** Venta de $1.000.000 con comisión de $30.000 descontada por la pasarela:

1. Base: $1.000.000 + $30.000 = $1.030.000
2. IVA al 19% (art. 468, 2026): **$195.700**
3. Lo que le consigna la pasarela: $1.030.000 + $195.700 − $30.000 = $1.195.700

El error frecuente es liquidar el IVA sobre el neto que llega a la cuenta. La ley manda liquidarlo sobre el valor total de la operación, no sobre lo que queda después de comisiones.""",
"ET-447", 2026, computos=[pct(1030000, 19), 1195700])

add("Le financié al cliente el pago del IVA y le cobro intereses. ¿Esos intereses llevan IVA?",
"""**No.** El parágrafo del art. 447 del ET los saca de la base gravable.

El texto dice: sin perjuicio de la causación del impuesto, cuando los responsables financien a sus adquirentes o usuarios **el pago del impuesto generado** por la venta o prestación, **los intereses por la financiación de ese impuesto no forman parte de la base gravable**.

**Ejemplo.** Venta de $5.000.000 con IVA de $950.000, financiado a un año con interés del 2% sobre el impuesto:

1. Base de IVA: $5.000.000
2. IVA: $950.000
3. Interés de financiación del IVA: $950.000 × 2% = $19.000
4. Ese interés **no** se suma a la base ni se le cobra IVA encima

**Ojo con el alcance.** La excepción es solo para los intereses que financian **el impuesto**. Los intereses que financian el **precio** del bien sí están cubiertos por la regla general del art. 447, que incluye los gastos de financiación ordinaria, extraordinaria o moratoria.""",
"ET-447", 2026, computos=[pct(5000000, 19), pct(950000, 2)])

add("Pagué un flete por cuenta de mi cliente y se lo facturo aparte. ¿Ese flete integra la base del IVA?",
"""**Sí.** El art. 448 del ET lo dice de forma expresa: integran la base gravable **los gastos realizados por cuenta o a nombre del adquirente o usuario**.

Fíjese en la diferencia con el art. 447. El art. 447 habla de gastos **del vendedor** incluidos en el valor de la operación (fletes, seguros, acarreos). El art. 448 cubre los gastos hechos **por cuenta o a nombre del comprador**. En ambos casos terminan en la base.

**Cálculo.** Mercancía de $800.000 más flete pagado por cuenta del cliente de $120.000:

1. Base: $800.000 + $120.000 = $920.000
2. IVA al 19% (art. 468, 2026): **$174.800**

**La otra hipótesis del art. 448.** También integran la base los **bienes proporcionados con motivo de la prestación de servicios gravados**, aunque su venta independiente no cause impuesto o esté exenta. Y los **reajustes del valor convenido** posteriores a la venta.""",
"ET-448", 2026, computos=[pct(920000, 19)])

add("En un servicio de impresión entrego la tinta y el papel. ¿Eso entra en la base del IVA?",
"""**Sí.** El art. 448 del ET incluye en la base gravable **el valor de los bienes proporcionados con motivo de la prestación de servicios gravados**, aunque la venta independiente de esos bienes no cause impuestos o esté exenta.

La lógica: si el bien se entrega como parte del servicio, su valor hace parte de lo que el cliente paga por el servicio, y el servicio está gravado.

**Cálculo.** Servicio de impresión de $2.000.000 con tinta y papel por $150.000:

1. Base: $2.000.000 + $150.000 = $2.150.000
2. IVA al 19% (art. 468, 2026): **$408.500**

**Consecuencia práctica.** No sirve facturar los insumos aparte ni "regalarlos" para reducir la base: si se entregan con motivo del servicio, se suman.

Recuerde que el art. 448 también incorpora los gastos hechos por cuenta o a nombre del adquirente y los reajustes posteriores del valor convenido.""",
"ET-448", 2026, computos=[pct(2150000, 19)])

add("Mi proveedor es una empresa vinculada a la mía y me financia la compra. ¿Esa financiación integra la base del IVA?",
"""**Sí, como regla general.**

El art. 449 del ET: los gastos de financiación que integran la base gravable incluyen también la **financiación otorgada por una empresa económicamente vinculada** al responsable que efectúe la operación gravada.

Y el mismo artículo amplía el concepto de vinculación: además de los casos del art. 450, hay vinculación cuando el **40% o más de los ingresos operacionales** de la entidad financiera provienen de la financiación de operaciones efectuadas por el responsable o sus vinculados económicos.

**Ejemplo.** Venta de $50.000.000 con financiación del vinculado por $2.000.000 de intereses:

1. Base: $50.000.000 + $2.000.000 = $52.000.000
2. IVA al 19% (art. 468, 2026): $9.880.000

**La excepción está en el art. 449-1:** si la sociedad que financia está **vigilada por la Superintendencia Bancaria**, esa financiación no forma parte de la base.""",
"ET-449", 2026, art="ET arts. 449 y 450", computos=[pct(52000000, 19)])

add("La financiación me la da un banco vigilado. ¿También se suma a la base del IVA?",
"""**No.** El art. 449-1 del ET exceptúa ese caso.

Dice que la financiación otorgada por una sociedad económicamente vinculada al responsable **no forma parte de la base gravable cuando dicha sociedad financiera es vigilada por la Superintendencia Bancaria**.

**Cómo se lee junto al art. 449.** El art. 449 mete en la base la financiación de vinculados; el art. 449-1 la saca cuando el vínculo es con una entidad financiera vigilada. Es decir:

| Quién financia | ¿Integra la base? |
|---|---|
| Vinculado no vigilado | Sí (art. 449) |
| Vinculado vigilado por la Superintendencia Bancaria | No (art. 449-1) |

**Ejemplo.** Venta de $20.000.000 con intereses de $800.000 cobrados por un banco vinculado y vigilado:

1. Base: $20.000.000 (los $800.000 quedan por fuera)
2. IVA al 19% (art. 468, 2026): $3.800.000

Si el mismo préstamo lo hiciera una sociedad del grupo no vigilada, la base sería $20.800.000 y el IVA $3.952.000.""",
"ET-449-1", 2026, art="ET arts. 449 y 449-1", computos=[pct(20000000, 19), pct(20800000, 19)])

add("¿Cuándo hay vinculación económica entre dos empresas para efectos del IVA?",
"""El art. 450 del ET enumera los casos. Los principales:

1. cuando la operación ocurre entre una **sociedad matriz y una subordinada**;
2. cuando ocurre entre **dos subordinadas de la misma matriz**;
3. cuando la operación se lleva a cabo entre dos empresas **cuyo capital pertenezca directa o indirectamente en 50% o más a la misma persona** natural o jurídica, con o sin residencia o domicilio en el país;
4. los demás supuestos que el artículo enumera a continuación.

**Para qué sirve.** La vinculación tiene dos efectos concretos en IVA:

- **base gravable:** la financiación de un vinculado entra en la base (art. 449), salvo que sea entidad vigilada (art. 449-1);
- **valor de la operación:** si hay subfacturación entre vinculados, se aplica el art. 453.

**Y el art. 451** precisa cuándo una sociedad es **subordinada**: cuando el 50% o más de su capital pertenece a la matriz, directamente o por intermedio de sus subordinadas, filiales o subsidiarias, entre otros supuestos.""",
"ET-450", 2026, art="ET arts. 450 y 451")

add("¿Cuándo se considera que una sociedad es subordinada?",
"""El art. 451 del ET fija tres supuestos principales:

1. cuando el **50% o más del capital** pertenece a la matriz, directamente, o por intermedio o en concurrencia con sus subordinadas, o con las filiales o subsidiarias de estas;
2. cuando las sociedades, conjunta o separadamente, tienen el **derecho de emitir los votos** constitutivos del quórum mínimo decisorio para designar representante legal o para contratar;
3. cuando en una compañía participan los supuestos que el artículo enumera a continuación.

**Por qué importa en IVA.** De la subordinación depende que exista vinculación económica (art. 450), y de ahí salen dos consecuencias:

- la financiación del vinculado entra o no en la base gravable (arts. 449 y 449-1);
- las operaciones entre vinculados quedan expuestas al ajuste por subfacturación del art. 453.

**Punto práctico.** No basta con que haya "control" en lenguaje coloquial: hay que ubicar el caso en uno de los supuestos del artículo, que son tasados.""",
"ET-451", 2026, art="ET arts. 450 y 451")

add("No emití factura por una venta. ¿Qué base usa la DIAN para liquidar el IVA?",
"""El **valor corriente en plaza**.

El art. 453 del ET: cuando se establece la **inexistencia de factura o documento equivalente**, o cuando esos documentos muestran como monto de la operación **valores inferiores al corriente en plaza**, se considera —salvo prueba en contrario— como valor de la operación atribuible a la venta o prestación gravada **el corriente en plaza**.

**Qué significa.** La carga se invierte: no es la DIAN la que debe probar el precio real, sino el contribuyente el que debe desvirtuar la presunción con prueba en contrario.

**Se conecta con dos artículos:**
- art. 463: la base gravable no puede ser inferior al valor comercial de los bienes o servicios en la fecha de la transacción;
- art. 464: el Gobierno puede fijar bases mínimas de liquidación para evitar que se declaren operaciones a precios notoriamente inferiores a los del comercio.

**Consecuencia.** No facturar no reduce el IVA: lo recalcula a un valor que probablemente sea mayor.""",
"ET-453", 2026, art="ET arts. 453, 463 y 464")

add("¿Los envases que el cliente me devuelve se restan de la base del IVA?",
"""**Sí, si son objeto de devolución por convenio o costumbre.**

El art. 454 del ET saca de la base gravable, además de los descuentos efectivos, **el valor de los empaques y envases cuando en virtud de convenios o costumbres comerciales sean materia de devolución**.

**Cálculo.** Venta de $1.000.000 con envases retornables por $60.000:

1. Base: $1.000.000 − $60.000 = $940.000
2. IVA al 19% (art. 468, 2026): **$178.600**

**Dos condiciones que hay que poder probar:** que exista el convenio o la costumbre de devolución, y que el valor esté identificado. Si el envase no se devuelve, no hay exclusión.

**No confundir con los descuentos.** Para los descuentos, el art. 454 exige que sean **efectivos**, que consten en la factura y que **no estén sujetos a condición** y sean normales según la costumbre comercial. Son requisitos distintos de los de los envases.""",
"ET-454", 2026, computos=[pct(940000, 19)])

add("Vendo un carro de un tercero y me quedo con una comisión. ¿Cuál es mi base de IVA?",
"""El art. 456 del ET lo resuelve para las ventas de **activos fijos realizadas habitualmente por cuenta y a nombre de terceros**: la base gravable está conformada por:

- **la parte del valor de la operación que le corresponda al intermediario**, más
- **la comisión, honorarios y demás emolumentos** a que tenga derecho por razón del negocio.

**Ejemplo.** Carro vendido en $60.000.000, comisión de $3.000.000 y sin otra participación en el valor:

1. Parte del valor que le corresponde: $0
2. Comisión: $3.000.000
3. Base: **$3.000.000**
4. IVA al 19% (art. 468, 2026): **$570.000**

**Ojo con el piso del art. 457.** La base así calculada no puede ser inferior al **3% del precio de venta**; y si es un automotor producido o ensamblado en el país con un año o menos de salida de fábrica, o nacionalizado hace un año o menos, el piso es el **5%**.

En el ejemplo, el 3% de $60.000.000 son $1.800.000, así que la base de $3.000.000 sí supera el piso.""",
"ET-456", 2026, art="ET arts. 456 y 457", computos=[pct(3000000, 19), pct(60000000, 3)])

add("¿Cuál es la base mínima de IVA cuando un intermediario vende un automotor nuevo por cuenta de terceros?",
"""El **5% del precio de venta**.

El art. 457 del ET fija dos pisos para la base del intermediario del art. 456:

- regla general: **3% del precio de venta**;
- automotores **producidos o ensamblados en el país con un año o menos de salida de fábrica**, o **nacionalizados hace un año o menos**: **5% del precio de venta**.

**Cálculo.** Automotor de $80.000.000 con un año o menos de salida de fábrica:

1. Piso: $80.000.000 × 5% = **$4.000.000**
2. Si la base calculada por comisión fuera menor, se usa $4.000.000
3. IVA al 19% (art. 468, 2026): $4.000.000 × 0,19 = **$760.000**

**Por qué existe el piso.** Evita que un intermediario declare una comisión simbólica para reducir el IVA, cuando el negocio real es la venta del vehículo.""",
"ET-457", 2026, computos=[pct(80000000, 5), pct(4000000, 19)])

add("Compré un carro usado en $30.000.000 y lo vendí en $38.000.000. ¿Sobre qué pago IVA?",
"""Sobre la **diferencia: $8.000.000**.

El art. 457-1 del ET: en la venta de **vehículos usados adquiridos de propietarios para quienes constituían activos fijos**, la base gravable es la **diferencia entre el valor total de la operación** (determinado según el art. 447) **y el precio de compra**. El mismo tratamiento aplica a aerodinos usados.

**Cálculo.**

1. Valor de venta: $38.000.000
2. Precio de compra: $30.000.000
3. Base: $38.000.000 − $30.000.000 = **$8.000.000**
4. IVA al 19% (art. 468, 2026): $8.000.000 × 0,19 = **$1.520.000**

**Dos condiciones para aplicar esta regla:**
- el vehículo debe haber sido **activo fijo** del propietario anterior;
- debe tratarse de un usado, no de uno nuevo.

**Caso especial del parágrafo 2:** en salvamentos de vehículos siniestrados por hurto e indemnizados por aseguradoras, se presume que la base es el **70% del valor de enajenación**.""",
"ET-457-1", 2026, computos=[pct(8000000, 19)])

add("Importé mercancía con base aduanera de $45.000.000 y pagué $6.750.000 de derechos. ¿Cuál es la base del IVA?",
"""**$51.750.000**, o sea la base aduanera **más** los derechos de aduana.

El art. 459 del ET: la base gravable del IVA en mercancías importadas es **la misma que se tiene en cuenta para liquidar los derechos de aduana, adicionada con el valor de ese gravamen**.

**Cálculo.**

1. Base aduanera: $45.000.000
2. Derechos de aduana: $6.750.000
3. Base de IVA: $45.000.000 + $6.750.000 = **$51.750.000**
4. IVA al 19% (art. 468, 2026): $51.750.000 × 0,19 = **$9.832.500**

**Causación.** El literal d) del art. 429: al tiempo de la nacionalización, y se liquida y paga junto con los derechos de aduana.

**Ojo:** no se suman al revés. Los derechos entran a la base del IVA, pero el IVA no entra a la base de los derechos.""",
"ET-459", 2026, art="ET arts. 429 y 459", computos=[pct(51750000, 19)])

add("Importé un equipo que incluye un servicio de instalación y una licencia. ¿Cómo se determina la base?",
"""El parágrafo del art. 459 del ET lo remite a las **normas de valoración aduanera**.

Dice: cuando se trate de mercancías **cuyo valor involucre la prestación de un servicio** o **resulte incrementado por la inclusión del valor de un bien intangible**, la base gravable se determina aplicando las normas sobre valoración aduanera.

**Qué implica.** No se separa "el equipo" del "servicio" ni de "la licencia" para intentar dejar por fuera la parte intangible: el valor se determina con las reglas aduaneras, que justamente incorporan esos componentes al valor de la mercancía.

**Consecuencia.** La base del IVA puede ser mayor que el precio de la factura del equipo solo, si la factura incluye instalación o licencia.

**Y recuerde** que sobre esa base se suman los derechos de aduana (primera parte del art. 459) antes de aplicar la tarifa general del art. 468.""",
"ET-459", 2026)

add("Compré un tiquete internacional en dólares por US$500. ¿Cómo calculo la base en pesos?",
"""Con el **tipo de cambio de la fecha de emisión**.

El art. 461 del ET: cuando la base gravable del servicio de transporte internacional de pasajeros está estipulada en moneda extranjera, se toma **el equivalente en moneda nacional con el tipo de cambio vigente en la fecha de emisión** del tiquete u orden de cambio.

**Cálculo.** US$500 con TRM de $4.100 el día de emisión, tiquete de ida y regreso:

1. Valor en pesos: US$500 × $4.100 = $2.050.000
2. Base (50% por ser ida y regreso, art. 461): **$1.025.000**
3. Si aplicara el impuesto, al 19% (art. 468, 2026): $194.750

**Dos precisiones del mismo artículo:**
- tiquete de **una vía**: se liquida sobre el valor total;
- tiquete de **ida y regreso**: sobre el **50%** del valor.

**Precaución:** la procedencia del impuesto depende de si el servicio queda en la exclusión del numeral 6 del art. 476.""",
"ET-461", 2026, computos=[pct(2050000, 50), pct(1025000, 19), 500, 4100])

add("En un contrato de vigilancia, ¿sobre qué parte se liquida el IVA?",
"""Sobre la parte correspondiente al **AIU: Administración, Imprevistos y Utilidad**.

El art. 462-1 del ET establece una base gravable especial para los servicios integrales de **aseo y cafetería, vigilancia** autorizados por la Superintendencia de Vigilancia Privada, **servicios temporales** de empresas autorizadas por el Ministerio del Trabajo, los prestados por cooperativas y precooperativas de trabajo asociado en cuanto a mano de obra, y los de sindicatos con personería vigente en contratos sindicales.

Y fija un piso: el AIU **no podrá ser inferior al diez por ciento (10%) del valor del contrato**.

**Cálculo.** Contrato de $200.000.000:

1. AIU mínimo: $200.000.000 × 10% = **$20.000.000**
2. La base del impuesto no puede ser menor a ese valor
3. La tarifa aplicable a esa base es la que señala el propio art. 462-1

**Requisito:** el contribuyente debe haber cumplido las obligaciones laborales, o de compensaciones en cooperativas, y las de seguridad social. Sin eso, no aplica la base especial.""",
"ET-462-1", 2026, computos=[pct(200000000, 10)])

add("La propiedad horizontal de mi edificio cobra parqueadero. ¿Quién responde por el IVA?",
"""**La persona jurídica constituida como propiedad horizontal**, o quien preste directamente el servicio.

El art. 462-2 del ET: en el IVA causado por la prestación directa del servicio de **parqueadero o estacionamiento en zonas comunes** por parte de las personas jurídicas constituidas como propiedad horizontal o sus administradores, son responsables **la persona jurídica constituida como propiedad horizontal o la persona que preste directamente el servicio**.

**Ejemplo.** Cuota mensual de parqueadero de $250.000:

1. Base: $250.000
2. IVA al 19% (art. 468, 2026): **$47.500**

**Ojo con el alcance.** La norma habla de la prestación **directa** en **zonas comunes** por parte de la propiedad horizontal. Si el parqueadero lo explota un tercero con contrato propio, el análisis cambia y hay que mirar quién presta el servicio.""",
"ET-462-2", 2026, computos=[pct(250000, 19)])

add("Vendí un bien por debajo de su valor comercial para pagar menos IVA. ¿Es válido?",
"""**No.** El art. 463 del ET pone un piso: en ningún caso la base gravable podrá ser inferior al **valor comercial** de los bienes o de los servicios **en la fecha de la transacción**.

**Ejemplo.** Vende en $5.000.000 un bien cuyo valor comercial es $7.000.000:

1. Base declarada: $5.000.000 (no procede)
2. Base legal: **$7.000.000**
3. IVA al 19% (art. 468, 2026): $1.330.000 en lugar de $950.000

**Se refuerza con dos artículos vecinos:**
- art. 453: si no hay factura o el valor es inferior al corriente en plaza, se toma el **corriente en plaza**, salvo prueba en contrario;
- art. 464: el Gobierno puede fijar **bases mínimas de liquidación** para evitar precios notoriamente inferiores a los del comercio.

**Conclusión.** El precio de la factura no es libre cuando está por debajo del valor comercial: la base se ajusta.""",
"ET-463", 2026, art="ET arts. 453, 463 y 464", computos=[pct(7000000, 19)])

add("¿Sobre qué base mínima se liquida el IVA de los licores de producción nacional?",
"""El art. 463 del ET tiene una regla especial en su parágrafo.

Para **licores de producción nacional**, la base no puede ser inferior al **40% del precio promedio nacional al detal**, fijado semestralmente por el DANE para la botella de aguardiente anisado de 750 c.c. Ese valor se aplica proporcionalmente si el envase tiene otro volumen.

Y si la operación se realiza **fuera del departamento donde se produjeron los licores**, la base mínima baja al **30%** de ese precio promedio.

**Ejemplo.** Precio promedio DANE de $40.000 por botella de 750 c.c.:

1. Dentro del departamento: base mínima = $40.000 × 40% = **$16.000**
2. Fuera del departamento: base mínima = $40.000 × 30% = **$12.000**

**Dos exclusiones que aclara el parágrafo:** la base del IVA de estos productos **no incluye** el impuesto al consumo ni la participación porcentual de la entidad territorial por la venta de licores consumidos en su jurisdicción.""",
"ET-463", 2026, computos=[pct(40000, 40), pct(40000, 30)])

add("¿Puede el Gobierno fijar una base mínima de IVA distinta al precio de la factura?",
"""**Sí.** El art. 464 del ET lo autoriza expresamente.

Dice que, con el fin de evitar que se declaren operaciones por **precios notoriamente inferiores a los vigentes en el comercio**, el Gobierno Nacional **podrá fijar bases mínimas de liquidación** acordes con el precio comercial de los respectivos artículos.

**Cómo convive con el art. 463.** El art. 463 ya pone un piso general: la base no puede ser inferior al valor comercial. El art. 464 permite que ese piso se materialice en **bases mínimas oficiales** para sectores o productos concretos.

**Qué implica para el contribuyente.** Si su precio de venta está por debajo de la base mínima fijada, liquida el IVA sobre la base mínima, no sobre su factura.

**Diferencia con el art. 465.** Ese otro artículo asigna al Ministerio de Minas y Energía fijar los **precios** de los refinados del petróleo para liquidar el IVA (excepto gasolina y ACPM, excluidos). Son mecanismos distintos: uno fija bases, el otro fija precios.""",
"ET-464", 2026, art="ET arts. 463, 464 y 465")

add("¿Cuál es la base del IVA de una cerveza si el precio incluye el impuesto al consumo?",
"""El **precio de venta menos el impuesto al consumo**.

El art. 475 del ET: en todos los casos, la base gravable del IVA de cervezas, sifones y refajos está constituida por el **precio de venta menos el impuesto al consumo** de que tratan el art. 185 y siguientes de la Ley 223 de 1995 o las normas que lo modifiquen o sustituyan.

**Cálculo.** Botella con precio de venta de $3.000 e impuesto al consumo de $800:

1. Precio de venta: $3.000
2. Menos impuesto al consumo: $800
3. Base de IVA: **$2.200**
4. IVA al 19% (art. 468, 2026): $2.200 × 0,19 = **$418**

**Por qué se resta.** Para evitar que el IVA se calcule sobre otro impuesto: el impuesto al consumo no forma parte de la base del IVA.

**Ojo:** el art. 512 del ET recuerda que el IVA de las cervezas de producción nacional, que se liquida conjuntamente con el impuesto al consumo, se sigue rigiendo por las normas anteriores al 29 de diciembre de 1983.""",
"ET-475", 2026, art="ET arts. 468, 475 y 512", computos=[pct(2200, 19), 2200, 800])

add("Ofrecí un descuento del 5% si el cliente me compra todo el año. ¿Puedo restarlo de la base del IVA?",
"""**Depende de cómo quede documentado.** Con la lectura literal del art. 454 del ET, un descuento **condicionado** no cumple los requisitos para restarse.

El artículo exige que los descuentos que no integran la base sean:
1. **efectivos**;
2. **consten en la factura** o documento equivalente;
3. **no estén sujetos a ninguna condición**;
4. y resulten **normales según la costumbre comercial**.

Su descuento está sujeto a una condición: que el cliente compre todo el año. Mientras la condición no se cumpla, no es un descuento efectivo e incondicional.

**Ejemplo.** Factura de $10.000.000 con descuento condicionado de $500.000:

- bajo la lectura literal: base $10.000.000, IVA al 19% = $1.900.000;
- si el descuento se hiciera incondicional y constara en la factura: base $9.500.000, IVA $1.805.000.

**Advertencia:** la exclusión de descuentos condicionados es una interpretación del requisito "no sujetos a condición", no una frase textual del artículo. Confírmela con su contador.""",
"ET-454", 2026, computos=[pct(10000000, 19), pct(9500000, 19)])

add("Cobro aparte la instalación de un equipo. ¿Esa instalación lleva IVA?",
"""**Sí.** El art. 447 del ET incluye expresamente las **instalaciones** entre los conceptos que integran la base gravable, junto con gastos de financiación, accesorios, acarreos, seguros, comisiones y garantías.

Y agrega algo decisivo: se incluyen **aunque se facturen o convengan por separado** y aunque, considerados independientemente, no estén sometidos a impuesto.

**Cálculo.** Equipo de $4.000.000 con instalación facturada aparte por $600.000:

1. Base: $4.000.000 + $600.000 = $4.600.000
2. IVA al 19% (art. 468, 2026): **$874.000**

**Consecuencia.** Facturar la instalación en documento separado no la saca de la base: el criterio es si hace parte de la operación, no cómo se documenta.

Si además entrega insumos con motivo del servicio, el art. 448 los suma a la base.""",
"ET-447", 2026, computos=[pct(4600000, 19)])

add("¿Puedo usar el precio de una factura entre empresas del mismo grupo aunque sea bajo?",
"""**No libremente.** Si hay vinculación económica, el precio bajo queda expuesto al ajuste del art. 453.

Ese artículo dispone que, cuando la factura muestra como monto de la operación **valores inferiores al corriente en plaza**, se considera —salvo prueba en contrario— como valor de la operación **el corriente en plaza**.

**Se suma al art. 463:** la base no puede ser inferior al **valor comercial** de los bienes o servicios en la fecha de la transacción. Y al art. 450, que define la vinculación económica (matriz y subordinada, dos subordinadas de la misma matriz, o capital común del 50% o más).

**Ejemplo.** Venta entre vinculadas por $10.000.000 cuando el corriente en plaza es $14.000.000:

1. Base declarada: $10.000.000
2. Base ajustada: **$14.000.000**
3. IVA al 19% (art. 468, 2026): $2.660.000 en vez de $1.900.000

**Carga de la prueba.** La presunción admite prueba en contrario, pero es el contribuyente quien debe aportarla.""",
"ET-453", 2026, art="ET arts. 450, 453 y 463", computos=[pct(14000000, 19), pct(10000000, 19)])
