# -*- coding: utf-8 -*-
"""Lote 1: IVA - hecho generador, causacion y responsables (30 ejemplos)."""
from common import ex, uvt, pct, money, NOTA

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


# --- art. 420: hechos sobre los que recae el impuesto -----------------------
add("¿Qué operaciones grava el IVA en Colombia?",
"""El art. 420 del ET enumera cinco hechos:

a) la **venta de bienes corporales muebles e inmuebles**, salvo los expresamente excluidos;
b) la **venta o cesión de derechos sobre intangibles**, pero solo los asociados con la propiedad industrial;
c) la **prestación de servicios** en el territorio nacional o desde el exterior, salvo los excluidos;
d) la **importación** de bienes corporales no excluidos expresamente;
e) la **circulación, venta u operación de juegos de suerte y azar**, salvo loterías y juegos operados exclusivamente por internet.

Fíjese en el patrón: en a, c y d el artículo dice "con excepción de los expresamente excluidos". El art. 420 no cierra la lista por sí solo; hay que cruzarlo con los excluidos (art. 424), los servicios exceptuados (art. 476) y los exentos (art. 477).

La tarifa general es la del art. 468 del ET: 19% para 2026.""",
"ET-420", 2026)

add("Licencié un software a una empresa colombiana. ¿Paga IVA por el literal b) del art. 420?",
"""**No por ese literal.** El literal b) del art. 420 del ET es más estrecho de lo que suele creerse: grava los intangibles **únicamente asociados con la propiedad industrial**.

Una licencia de software no encaja ahí en principio. Eso no la libera: hay que ver si es prestación de servicios y, sobre todo, si viene del exterior.

El parágrafo 3 del art. 420 dice que los servicios prestados y los intangibles licenciados **desde el exterior** se entienden prestados o adquiridos **en Colombia** cuando el usuario directo o destinatario tiene aquí su residencia fiscal, domicilio, establecimiento permanente o la sede de su actividad económica.

O sea: el artículo no dice "el software paga IVA". Dice que ciertos intangibles de propiedad industrial están gravados y que lo adquirido del exterior se ubica en Colombia según el destinatario. La calificación del software exige esa segunda regla, no el literal b) aislado.""",
"ET-420", 2026)

add("Contraté un servicio con una empresa del exterior para mi negocio en Bogotá. ¿Se entiende prestado en Colombia?",
"""**Sí, por regla general.** El parágrafo 3 del art. 420 del ET: los servicios prestados desde el exterior se entienden prestados **en el territorio nacional** y causan el impuesto cuando el usuario directo o destinatario tenga en Colombia residencia fiscal, domicilio, establecimiento permanente o la sede de su actividad económica.

**Excepciones del parágrafo 4:** los servicios de reparación y mantenimiento de naves y aeronaves prestados en el exterior, y los arrendamientos de naves, aeronaves y demás bienes muebles destinados al transporte internacional por empresas de esa actividad.

También revise el parágrafo 2: los servicios relacionados con inmuebles se entienden prestados donde está el inmueble, y los culturales, artísticos, de carga, descarga, trasbordo y almacenaje, donde se realizan materialmente.

Si el proveedor no tiene presencia en el país, además del IVA puede haber retención por pagos al exterior (art. 408 del ET).""",
"ET-420", 2026)

_b3 = uvt(3, 2026)
add("Un bingo cobra por silla. ¿Sobre qué base se liquida el IVA de cada silla en 2026?",
f"""Sobre **${_b3.s}**, que es el valor de **3 UVT de 2026**.

El art. 420 del ET fija bases en UVT para los juegos de suerte y azar. Para el bingo dice que la base gravable mensual es el valor correspondiente a **tres (3) UVT por cada silla**.

1. Cifra: 3 UVT
2. Valor crudo: 3 × $52.374 = ${money(_b3.raw)}
3. Art. 868 del ET: como el resultado pasa de $10.000, se aproxima al múltiplo de mil
4. Base gravable: **${_b3.s}**

El mismo art. 420 ordena aplicar la tarifa general del IVA, que para 2026 es el 19% del art. 468. El IVA por silla sería ${money(pct(_b3.pesos, 19))}.

Un detalle: el valor del IVA a cargo del responsable **no forma parte del valor de la apuesta**.""",
"ET-420", 2026, computos=[_b3, pct(_b3.pesos, 19)])

_b290 = uvt(290, 2026)
add("¿Cuál es la base de IVA de una mesa de juego en un casino, en pesos de 2026?",
f"""**${_b290.s}** por mesa.

El art. 420 del ET dispone que la base gravable mensual de las **mesas de juego** es el valor correspondiente a **doscientos noventa (290) UVT**.

1. 290 UVT × $52.374 = ${money(_b290.raw)}
2. Regla del art. 868 del ET: más de $10.000, se aproxima al múltiplo de mil
3. Base: **${_b290.s}**

Con la tarifa general del 19% (art. 468, vigente en 2026), el IVA por mesa sería ${money(pct(_b290.pesos, 19))} al mes.

Ojo con no confundir las bases: el art. 420 usa 290 UVT para mesas de juego, 20 UVT para juegos localizados tipo maquinitas, 10 UVT para máquinas tragamonedas en locales cuya actividad principal es otra y 3 UVT por silla en bingo.""",
"ET-420", 2026, computos=[_b290, pct(_b290.pesos, 19)])

_b10 = uvt(10, 2026)
add("Tengo un local de comidas y adentro unas máquinas tragamonedas. ¿Cuál es la base de IVA?",
f"""**${_b10.s}** mensuales por máquina.

El art. 420 del ET tiene una regla específica para las **máquinas electrónicas tragamonedas que operan en locales cuya actividad comercial principal puede ser diferente a juegos de suerte y azar**: la base gravable es el valor correspondiente a **diez (10) UVT**.

1. 10 UVT × $52.374 = ${money(_b10.raw)}
2. Art. 868 del ET: más de $10.000, al múltiplo de mil más cercano
3. Base: **${_b10.s}**

Compare con las otras bases del mismo artículo: 20 UVT para juegos localizados tipo maquinitas en un local de juego, 290 UVT para mesas y 3 UVT por silla en bingo.

El IVA se liquida con la tarifa general del 19% (art. 468, 2026): ${money(pct(_b10.pesos, 19))} por máquina al mes.""",
"ET-420", 2026, computos=[_b10, pct(_b10.pesos, 19)])

add("¿Las loterías pagan IVA?",
"""**No.** El literal e) del art. 420 del ET grava la circulación, venta u operación de juegos de suerte y azar, **con excepción de las loterías** y de los juegos de suerte y azar operados **exclusivamente por internet**.

Es una exclusión que trae el propio hecho generador: no hay que buscarla en otra lista.

Para los juegos que sí quedan gravados, el mismo artículo precisa que el impuesto se causa **en el momento de la realización de la apuesta** o de la expedición del documento, formulario, boleta o instrumento que da derecho a participar. El responsable es el **operador del juego**.

También define que son documentos equivalentes a la factura la boleta, el formulario, el billete o el documento de participación, y que si para jugar no se requiere documento, debe expedirse factura.""",
"ET-420", 2026)

add("Retiré mercancía del inventario para amoblar la oficina. ¿Eso genera IVA?",
"""**Sí.** El literal b) del art. 421 del ET considera venta **los retiros de bienes corporales muebles e inmuebles hechos por el responsable para su uso o para formar parte de los activos fijos de la empresa**.

No importa que no haya cliente ni precio: la ley lo trata como venta.

**La base.** El art. 458 del ET resuelve ese punto: en los retiros del literal b) del art. 421, la base gravable es el **valor comercial de los bienes**.

**Ejemplo.** Si retira sillas y escritorios cuyo valor comercial es $6.000.000, la base es $6.000.000 y el IVA al 19% (art. 468, 2026) es $1.140.000.

Ojo: el literal b) habla de retiros "para su uso" o "para activos fijos". Si el retiro es para regalar a un tercero, no entra por ese literal sino por el a), que grava toda transferencia de dominio a título gratuito u oneroso.""",
"ET-421", 2026, art="ET arts. 421 y 458", computos=[pct(6000000, 19)])

add("Doné mercancía de mi empresa a una fundación. ¿Se considera venta para efectos de IVA?",
"""**Sí.** El literal a) del art. 421 del ET considera venta **todos los actos que impliquen transferencia del dominio, a título gratuito u oneroso**, de bienes corporales muebles e inmuebles y de los intangibles del literal b) del art. 420.

La palabra clave es "gratuito": una donación es transferencia de dominio sin precio, y por eso entra.

El mismo literal aclara que da igual la designación del contrato y las condiciones pactadas, y que aplica tanto si se hace a nombre propio, por cuenta de terceros a nombre propio, o por cuenta y a nombre de terceros.

**La base.** Como no hay precio, el art. 463 del ET pone un piso: la base gravable no puede ser inferior al **valor comercial** de los bienes en la fecha de la transacción.

**Ojo con el parágrafo del art. 421.** No se considera venta la donación que hacen **entidades estatales** de mercancías aprehendidas, decomisadas o abandonadas a favor de la Nación, ni su asignación o entrega para extinguir deudas. Esa excepción es para entidades estatales, no para una empresa privada.""",
"ET-421", 2026)

add("Construí unas divisiones fijas dentro de mi local con materiales que yo mismo fabrico. ¿Hay IVA?",
"""**Sí, por el literal c) del art. 421 del ET.**

Ese literal considera venta **las incorporaciones de bienes corporales muebles a inmuebles, o a servicios no gravados, así como la transformación de bienes gravados en bienes no gravados**, cuando esos bienes hayan sido creados, construidos, fabricados, elaborados o procesados **por quien efectúa la incorporación o transformación**.

Su caso encaja en las dos condiciones:
1. hubo incorporación de bienes muebles a un inmueble;
2. los bienes los fabricó usted mismo.

**Por qué existe esta regla.** Evita que un responsable del IVA se salte el impuesto usando su propio producto en algo que no se factura.

**Relación con el art. 422.** Ese artículo complementa la idea: también se consideran bienes corporales muebles los que adquieren individualidad mediante procesos de montaje, instalación o similares y que se adhieren a inmuebles.

**La base** sería el valor comercial de lo incorporado, por aplicación del art. 463 del ET.""",
"ET-421", 2026, art="ET arts. 421 y 422")

add("Una entidad del Estado nos donó mercancía decomisada. ¿Esa entrega nos genera IVA?",
"""**No.** El parágrafo del art. 421 del ET saca expresamente tres situaciones de la definición de venta:

a) la **donación** que hacen entidades estatales de mercancías **aprehendidas, decomisadas o abandonadas** a favor de la Nación, conforme a la regulación aduanera;
b) la **asignación** de esas mercancías a favor de la Nación que hagan entidades estatales, cuando las requieran para cumplir sus funciones;
c) la **entrega** de esas mercancías por entidades estatales para **extinguir deudas** a su cargo.

Su caso es el literal a): donación de mercancía decomisada por una entidad estatal. No se considera venta y por tanto no genera IVA en cabeza de quien la recibe.

**Ojo con el alcance.** La excepción cubre la donación *hecha por entidades estatales*. Si la donación la hace un particular, vuelve a aplicar el literal a) del art. 421 y sí se considera venta.""",
"ET-421", 2026)

add("Compré un ascensor y lo instalé en un edificio. ¿Es bien mueble o inmueble para IVA?",
"""Para el IVA se trata como **bien corporal mueble**, aunque quede adherido al edificio.

El art. 422 del ET dispone que también se consideran bienes corporales muebles **los bienes que adquieren su individualidad mediante procesos de montaje, instalación u otros similares y que se adhieren a inmuebles**.

Eso importa por dos razones:

1. **Hecho generador.** El literal a) del art. 420 grava la venta de bienes corporales muebles e inmuebles, así que en ambos casos hay IVA. La calificación sirve para otras reglas, no para escapar del impuesto.
2. **Causación.** El art. 429 fija el momento según el tipo de operación. Si se trata de un servicio de instalación, aplica el literal c) (factura, terminación o pago, el que sea anterior); si es venta con instalación, el literal a).

**La base** sería el valor total de la operación conforme al art. 447 del ET, que incluye instalaciones y accesorios aunque se facturen por separado.""",
"ET-422", 2026)

add("Vendí mercancía el 5 de marzo de 2026 y el cliente paga en abril. ¿Cuándo se causa el IVA?",
"""**El 5 de marzo de 2026**, fecha de la factura.

El literal a) del art. 429 del ET: en las ventas el impuesto se causa **en la fecha de emisión de la factura o documento equivalente** y, a falta de estos, en el momento de la **entrega**. Aplica aunque se haya pactado reserva de dominio, pacto de retroventa o condición resolutoria.

El pago no mueve la causación en una venta. Eso es distinto de lo que pasa en servicios.

**Compare con servicios (literal c):** allí se causa en la fecha de la factura, o en la de terminación del servicio, o en la del pago o abono en cuenta, **la que fuere anterior**. En servicios el pago sí puede adelantar la causación; en ventas, no.

**Consecuencia práctica:** el IVA de esa venta entra en la declaración del período en que se emitió la factura, no en el del recaudo.""",
"ET-429", 2026)

add("Presté un servicio en febrero, facturé en marzo y me pagaron en abril de 2026. ¿Cuándo se causa?",
"""**En febrero de 2026**, porque es la fecha más antigua de las tres.

El literal c) del art. 429 del ET dice que en las prestaciones de servicios el impuesto se causa en la fecha de emisión de la factura o documento equivalente, **o en la fecha de terminación de los servicios o del pago o abono en cuenta, la que fuere anterior**.

Sus tres fechas:
1. terminación del servicio: febrero
2. factura: marzo
3. pago: abril

La anterior es febrero, así que ahí se causó.

**Por qué la regla es distinta a la de ventas.** En bienes manda la factura (o la entrega); en servicios manda el hecho más temprano entre terminación, factura y pago. Eso evita que un prestador aplace el impuesto facturando tarde.

**Ojo:** si el pago o abono en cuenta se registra antes de terminar el servicio, ese anticipo también adelanta la causación.""",
"ET-429", 2026)

add("¿En qué momento se causa el IVA de una importación?",
"""**Al tiempo de la nacionalización del bien.**

El literal d) del art. 429 del ET: en las importaciones el impuesto se causa al momento de la **nacionalización**, y se liquida y paga **conjuntamente con la liquidación y pago de los derechos de aduana**.

Eso significa que el IVA de la importación no espera a la venta del bien en el país: se paga en la misma operación aduanera.

**La base** la fija el art. 459 del ET: es la misma que se tiene en cuenta para liquidar los derechos de aduana, **adicionada con el valor de ese gravamen**.

**Ejemplo numérico.** Si la base aduanera es $20.000.000 y los derechos de aduana son $3.000.000, la base de IVA es $23.000.000 y el IVA al 19% (art. 468, 2026) es $4.370.000.

Recuerde que el art. 428 del ET tiene una lista de importaciones que no causan el impuesto.""",
"ET-429", 2026, art="ET arts. 429, 459 y 468", computos=[pct(23000000, 19)])

add("Vendí un equipo en $10.000.000 y tres meses después acordamos un aumento de $2.000.000. ¿Ese mayor valor lleva IVA?",
"""**Sí, y se causa cuando se produce el aumento.**

El parágrafo del art. 429 del ET lo dice: cuando el valor convenido sufre un aumento con posterioridad a la venta, **se genera el impuesto sobre ese mayor valor, en la fecha en que este se cause**.

**Cálculo.**

1. Mayor valor: $2.000.000
2. Tarifa general 2026 (art. 468): 19%
3. IVA sobre el mayor valor: $2.000.000 × 0,19 = **$380.000**

El art. 448 del ET refuerza la idea: los **reajustes del valor convenido causados con posterioridad a la venta** forman parte de la base gravable.

**Ojo con la fecha.** No es la fecha de la venta original sino la del reajuste. Si el aumento se pactó en junio de 2026, ese IVA va al período de junio.

Y si el cliente ya había pagado, el mayor valor se factura aparte, pero sigue llevando el 19%.""",
"ET-429", 2026, art="ET arts. 429 y 448", computos=[pct(2000000, 19)])

add("Compré un tiquete aéreo internacional de ida y regreso. ¿Sobre qué valor se liquida el impuesto?",
"""Sobre el **50% del valor del tiquete**, según el art. 431 del ET.

Ese artículo regula la causación en el servicio de transporte internacional de pasajeros del numeral 6 del art. 476 y dispone:

- el impuesto se causa en el momento de la **expedición de la orden de cambio**, o del **conocimiento por parte del responsable de la emisión del tiquete**;
- se liquida sobre el **valor total** del tiquete u orden de cambio cuando se expiden **de una vía solamente**;
- y sobre el **cincuenta por ciento (50%)** de su valor cuando se expiden **de ida y regreso**.

**Ejemplo.** Tiquete de ida y regreso por $4.000.000: base = $4.000.000 × 50% = $2.000.000.

El art. 461 del ET repite la regla para la base gravable y agrega que, si está estipulada en moneda extranjera, se toma el equivalente en moneda nacional al tipo de cambio de la fecha de emisión.

**Precaución:** el art. 431 regula la causación y la base, pero no decide si el tiquete está gravado. Eso depende de si el servicio queda excluido por el art. 476; si está excluido, no hay IVA aunque exista la regla del 50%.""",
"ET-431", 2026, art="ET arts. 431, 461 y 476")

add("¿Cuándo se causa el IVA del servicio telefónico?",
"""**En el momento del pago que hace el usuario.**

El art. 432 del ET es una excepción a la regla general de servicios del art. 429: para el servicio de teléfonos de que tratan los **numerales 10 y 11 del art. 476**, el gravamen se causa **en el momento del pago** correspondiente.

Es decir, aquí no manda la factura ni la terminación del servicio: manda el recaudo.

**Contraste con la regla general.** El literal c) del art. 429 dice que en servicios se causa en la factura, en la terminación o en el pago, **la que fuere anterior**. El art. 432 desplaza esa regla para telefonía y deja solo el pago.

**Por qué importa.** Si el operador factura en marzo y el usuario paga en abril, el IVA se causa en abril. Un pagador que se atrasa corre la causación.""",
"ET-432", 2026)

add("¿Cuándo se causa el IVA de una póliza de seguros?",
"""**Cuando la compañía conoce en su sede principal la emisión de la póliza.**

El art. 433 del ET: en el servicio de seguros del numeral 12 del art. 476, el impuesto se causa **en su integridad** en el momento en que la compañía conoce, en su sede principal, la emisión de la póliza, del anexo que otorgue el amparo o de su renovación.

**Coaseguros.** Cuando se trata de coaseguros del art. 1095 del Código de Comercio, el impuesto se causa en su integridad con base en la póliza, anexo o renovación que emita la **compañía líder**, y sobre esos documentos se fija el valor total.

**Dos reglas vecinas que conviene no mezclar:**
- art. 434: en los certificados de seguro de transporte expedidos **después** de los despachos de mercancías, el impuesto se causa sobre ese certificado;
- art. 435: en pólizas de seguros generales (casco, aviación) con primas fraccionadas, el impuesto se paga sobre la prima de **cada certificado periódico**.""",
"ET-433", 2026)

add("ExpEDí un certificado de seguro de transporte después de despachar la mercancía. ¿Cuándo se causa el IVA?",
"""**Sobre ese certificado, y cuando se expide.**

El art. 434 del ET: en los **certificados de seguro de transporte** que se expidan **con posterioridad a los despachos de las mercancías**, el impuesto se causa **sobre tal certificado**.

La lógica es que el certificado posterior es el documento que materializa el amparo, así que él —y no el despacho— marca el hecho gravado.

**Compare con el art. 435:** en pólizas de seguros generales (casco, aviación) donde la Superintendencia permite fraccionar primas, el impuesto se paga sobre la prima de **cada certificado periódico** que la compañía emita con base en la póliza original. También allí manda el certificado, no la póliza matriz.

**Y con el art. 433:** en seguros del numeral 12 del art. 476 la regla es el conocimiento de la emisión de la póliza, el anexo o la renovación en la sede principal.""",
"ET-434", 2026)

add("Tengo una póliza de casco con primas fraccionadas. ¿Pago el IVA de toda la prima de una vez?",
"""**No: sobre la prima de cada certificado periódico.**

El art. 435 del ET: en las pólizas de **seguros generales (casco, aviación)** para las cuales la Superintendencia permita el fraccionamiento de primas, el impuesto debe pagarse sobre la **prima correspondiente a cada uno de los certificados periódicos** que las compañías emitan en aplicación de la póliza original.

**Ejemplo.** Póliza anual con prima de $12.000.000 fraccionada en 12 certificados de $1.000.000:

1. Base de cada certificado: $1.000.000
2. Tarifa general 2026 (art. 468): 19%
3. IVA por certificado: $190.000
4. IVA del año: $190.000 × 12 = $2.280.000

El total coincide con aplicar el 19% a la prima anual, pero el impuesto se causa y se paga **certificado por certificado**, no de contado al inicio.

Eso cambia el período en que entra cada IVA y, por tanto, la declaración.""",
"ET-435", 2026, computos=[pct(1000000, 19), pct(1000000, 19) * 12])

add("Tomé un seguro de daños en dólares. ¿A qué tasa lo paso a pesos para el IVA?",
"""Al **tipo de cambio vigente en la fecha de emisión** de la póliza, del anexo de amparo o de su renovación.

El art. 436 del ET: en los seguros de daños autorizados en moneda extranjera por el Superintendente Bancario, conforme a los artículos 98 a 100 del Decreto 444 de 1967, el impuesto **se pagará en pesos colombianos al tipo de cambio vigente en la fecha de emisión** del documento que corresponda.

**Ejemplo.** Prima de US$2.000 y TRM de $4.000 el día de emisión:

1. Base en pesos: US$2.000 × $4.000 = $8.000.000
2. IVA al 19% (art. 468, 2026): $1.520.000

**Por qué la fecha importa.** Si la TRM sube entre la emisión y el pago, no se recalcula: la ley fija la fecha de emisión, no la de pago.

Es la misma lógica del art. 461 para el transporte internacional de pasajeros, que también usa el tipo de cambio de la fecha de emisión.""",
"ET-436", 2026, computos=[pct(8000000, 19)])

add("¿Quiénes son responsables del IVA?",
"""El art. 437 del ET enumera los responsables:

a) en las **ventas**, los **comerciantes**, en cualquier fase de producción y distribución, y quienes sin ser comerciantes ejecuten habitualmente actos similares;
b) en la **venta de aerodinos**, tanto los comerciantes como los **vendedores ocasionales**;
c) quienes **presten servicios**;
d) los **importadores**;
e) los contribuyentes del **régimen común** cuando realicen compras o adquieran servicios (para efectos de la retención).

**Dos detalles que suelen pasarse por alto:**

1. La palabra "habitualmente" en el literal a) es clave: un acto aislado no convierte a alguien en responsable.
2. El literal b) es una excepción al criterio de habitualidad: en aerodinos, hasta el vendedor ocasional responde.

El art. 437 también fija las condiciones para ser responsable y remite a las cuantías en UVT, que se actualizan cada año. Para saber si usted es responsable, hay que revisar esas condiciones con la UVT de 2026 ($52.374).""",
"ET-437", 2026)

add("Vendí un avión de mi propiedad, una sola vez. ¿Soy responsable de IVA?",
"""**Sí.** El literal b) del art. 437 del ET incluye expresamente, como responsables en las ventas de **aerodinos**, tanto a los comerciantes como a los **vendedores ocasionales**.

Es una excepción a la regla del literal a), que exige habitualidad. En aerodinos no importa que sea una venta aislada: usted responde.

**Cuidado con la interacción con el art. 420.** El parágrafo 1 de ese artículo dice que el IVA no se aplica a las ventas de activos fijos, **salvo** las excepciones previstas para inmuebles de uso residencial, automotores y demás activos fijos que se vendan habitualmente a nombre y por cuenta de terceros, y **aerodinos**.

Los dos artículos apuntan en la misma dirección: los aerodinos quedan dentro del impuesto aunque la venta sea ocasional.

**La base** sería el valor total de la operación (art. 447) y la tarifa el 19% del art. 468 para 2026.""",
"ET-437", 2026, art="ET arts. 420, 437 y 447")

add("Vendo por cuenta de un tercero pero a nombre mío (comisión). ¿Quién responde por el IVA?",
"""**Los dos: usted y el tercero.**

El art. 438 del ET, para las ventas **por cuenta de terceros a nombre propio** —como la comisión—, dice que son responsables **tanto quien realiza la venta a nombre propio como el tercero por cuya cuenta se realiza el negocio**.

**Cómo se reparte la base.** El art. 455 del ET lo precisa:
- para el **intermediario**, la base gravable es el **valor total de la venta**;
- para el **tercero** por cuya cuenta se vende, ese mismo valor **disminuido en la parte que le corresponda al intermediario**.

**Ejemplo.** Venta por $10.000.000 con comisión de $1.000.000:
- base del intermediario: $10.000.000
- base del tercero: $9.000.000

**Ojo con las otras dos figuras del art. 438.** En ventas por cuenta y a nombre de terceros con contrato estimatorio, responden el intermediario y el tercero. En ventas por cuenta y a nombre de terceros sin esa participación, la regla cambia. La calificación del contrato decide.""",
"ET-438", 2026, art="ET arts. 438 y 455")

add("Vendo solo productos de la canasta familiar exentos. ¿Soy responsable de IVA?",
"""**No por esas ventas.** El art. 439 del ET: los comerciantes **no son responsables ni están sometidos al régimen del IVA en lo concerniente a las ventas de los bienes exentos**.

Es una regla importante y poco intuitiva: vender bienes **exentos** no convierte a nadie en responsable por esa actividad.

**No confundir exento con excluido.** Son figuras distintas:
- **exento** (art. 477): el bien está dentro del IVA pero con tarifa 0%, y da derecho a compensación y devolución;
- **excluido** (art. 424): el bien está fuera del impuesto, no lo causa.

El art. 439 habla de **exentos**. Aun así, la conclusión práctica es la misma para la responsabilidad: quien solo vende esos bienes no queda sometido al régimen por esa razón.

**Advertencia:** si además vende bienes gravados o presta servicios gravados, esa otra actividad sí lo puede volver responsable, y ahí entra el análisis de cuantías del art. 437.""",
"ET-439", 2026, art="ET arts. 439, 424 y 477")

add("¿Quién se considera productor para efectos del IVA de la carne y la leche?",
"""El art. 440 del ET da una definición general y luego tres casos concretos.

**Regla general:** es productor **quien agrega uno o varios procesos a las materias primas o mercancías**.

**Para el art. 477 (bienes exentos), el artículo precisa:**
- en relación con las **carnes**, es productor el **dueño de los bienes que los sacrifique o los haga sacrificar**;
- en relación con la **leche**, el **ganadero productor**;
- respecto de los **huevos**, el **avicultor**.

**Por qué importa.** La calidad de productor determina quién puede acceder al tratamiento de los bienes exentos del art. 477 y a la devolución del art. 481. No basta con vender el bien: hay que estar en el rol que la norma define.

Fíjese en el caso de la carne: no es productor el que la transporta ni el que la vende al detal, sino el dueño que sacrifica o manda sacrificar.""",
"ET-440", 2026)

add("Mi club social arrienda el salón a un tercero. ¿Eso causa IVA?",
"""**Sí, si el club es responsable del impuesto.**

El art. 441 del ET define a los **clubes sociales o deportivos responsables** como las **personas jurídicas que tienen sede social** para reunión, recreo o práctica de deporte de sus asociados. La sede puede ser **propia o ajena**.

Y el art. 460 del ET fija la base: el impuesto se causa sobre **todo pago que reciba el club de sus asociados o de terceros**, por cualquier concepto que constituya ingreso en razón de su actividad.

Ese "cualquier concepto" y ese "de terceros" cubren el arriendo del salón.

**Ejemplo.** Arriendo de salón por $1.500.000: base $1.500.000, IVA al 19% (art. 468, 2026) = $285.000.

**Requisito:** que sea persona jurídica con sede social. Un grupo informal de vecinos que se reúne en una casa no encaja en la definición.""",
"ET-441", 2026, art="ET arts. 441 y 460", computos=[pct(1500000, 19)])

add("En el transporte internacional de pasajeros, ¿quién es el responsable del IVA?",
"""**La empresa marítima o aérea que emite el tiquete o expide la orden de cambio.**

El art. 442 del ET lo dice expresamente para el servicio de transporte internacional de pasajeros al que remite el art. 476: el responsable es la **empresa marítima o aérea** que emita el tiquete o expida la orden de cambio.

Eso tiene una consecuencia práctica: si usted compra el tiquete por una agencia de viajes, la agencia no es la responsable del impuesto; lo es la empresa de transporte que emite el documento.

**Causación y base** están en el art. 431: se causa con la expedición de la orden de cambio o el conocimiento de la emisión del tiquete, y la base es el valor total en tiquetes de una vía o el 50% en ida y regreso.

**Recuerde** que la procedencia del impuesto depende de la exclusión del art. 476; el art. 442 solo asigna la responsabilidad.""",
"ET-442", 2026, art="ET arts. 431, 442 y 476")

add("¿Quién responde por el IVA de los servicios financieros gravados?",
"""El art. 443-1 del ET enumera: los **establecimientos bancarios, corporaciones financieras, corporaciones de ahorro y vivienda, compañías de financiamiento comercial, almacenes generales de depósito** y las demás entidades financieras o de servicios financieros sometidos a vigilancia de la Superintendencia Bancaria, de naturaleza comercial o cooperativa.

**La excepción que trae el mismo artículo:** las **sociedades administradoras de fondos de pensiones y cesantías** y otras entidades que el texto excluye.

**Cómo se determina el impuesto.** El art. 486-1 del ET: en servicios financieros se aplica la tarifa a la base gravable, integrada en cada operación por el **valor total de las comisiones y demás remuneraciones** que perciba el responsable, cualquiera sea su denominación.

Ese mismo artículo aclara que la regla no aplica a los servicios de los numerales 2, 16 y 23 del art. 476, ni al servicio de seguros, que se rige por reglas especiales.

**Ejemplo.** Comisión de $500.000: base $500.000, IVA al 19% = $95.000.""",
"ET-443-1", 2026, art="ET arts. 443-1 y 486-1", computos=[pct(500000, 19)])

add("¿Quiénes responden por el IVA en la venta de gasolina y otros derivados del petróleo?",
"""El art. 444 del ET: en la venta de productos derivados del petróleo son responsables **los productores, los importadores, los vinculados económicos de unos y otros, los distribuidores mayoristas y los comercializadores industriales**.

Fíjese en que la lista es más amplia que en otros bienes: incluye a los **vinculados económicos** de productores e importadores.

**Base gravable.** El art. 467 del ET tiene reglas propias. Para combustibles, por ejemplo:
- para el **productor o importador**: el Ingreso al Productor (IP);
- para el **distribuidor mayorista o comercializador industrial**: el ingreso al productor o comercializador del combustible y del alcohol carburante o biocombustible en la proporción autorizada por el Ministerio de Minas y Energía.

**Precios.** El art. 465 del ET asigna al Ministerio de Minas y Energía la fijación de precios de los refinados para liquidar el IVA, **excepto gasolina y ACPM**, que están excluidos.

**Descuento.** El parágrafo del art. 444 remite al art. 488: el IVA facturado en la adquisición puede descontarse si se cumplen las condiciones allí previstas.""",
"ET-444", 2026, art="ET arts. 444, 465 y 467")
