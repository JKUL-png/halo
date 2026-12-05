# -*- coding: utf-8 -*-
"""Lote 10: IVA en importaciones y exportaciones (14 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Qué importaciones no causan IVA?",
"""El art. 428 del ET trae la lista. Entre las que menciona el texto:

- **literal b:** la introducción de materias que van a ser transformadas en desarrollo del **plan importación-exportación** de la Sección Segunda del Capítulo X del Decreto-Ley 444 de 1967;
- **literal c:** los artículos destinados al **servicio oficial de la misión** y de los **agentes diplomáticos o consulares extranjeros** y misiones técnicas extranjeras, amparados por privilegios, conforme a la reciprocidad diplomática;
- **literal d:** las importaciones de **armas y municiones** que se hagan para la **defensa nacional**;
- **literal e:** la **importación temporal de maquinaria pesada** para industrias básicas, siempre que esa maquinaria **no se produzca en el país**.

**Y hay más artículos que excluyen importaciones:** el art. 423-1 (premios internacionales), el art. 428-1 (equipos para investigación) y el art. 480 (donaciones para deporte, salud, investigación y educación).

**Ojo con el art. 482-1:** no se puede aplicar exención ni exclusión en importaciones de bienes que tengan **producción nacional** y estén gravados.

**Causación:** al tiempo de la nacionalización, y se liquida y paga junto con los derechos de aduana (art. 429, literal d).""",
"ET-428", 2026, art="ET arts. 423-1, 428, 428-1, 429, 480 y 482-1")

add("¿Qué es el plan importación-exportación del literal b) del art. 428?",
"""Es un mecanismo por el cual **no causan IVA** las importaciones de materias que van a ser **transformadas** en su desarrollo.

El literal b) del art. 428 del ET excluye del impuesto: la introducción de materias que van a ser transformadas en desarrollo del **plan importación-exportación de que trata la Sección Segunda del Capítulo X del Decreto-Ley 444 de 1967**.

**La lógica.** Si la materia prima entra para transformarse y el producto sale exportado, gravar la importación sería un costo que después habría que devolver. El mecanismo evita ese círculo.

**Qué exige.** Que la materia se destine a **transformación** dentro del plan, y que el régimen del Decreto-Ley 444 de 1967 se cumpla.

**Ejemplo.** Una empresa que importa insumos para producir bienes que exportará, dentro del plan: la importación de esos insumos no causa IVA.

**Ojo:** no es una exención general para insumos. Es para los que entran en el plan y se transforman.

**Relación:** el art. 481, literal b), trata aparte la venta en el país a sociedades de comercialización internacional.""",
"ET-428", 2026, art="ET arts. 428 y 481")

add("Un diplomático quiere vender su carro importado con franquicia antes del año. ¿Qué pasa?",
"""**Se causa el IVA, con intereses moratorios incrementados en 50%.**

El literal c) del art. 428 del ET, al excluir las importaciones de misiones y agentes diplomáticos, advierte: tratándose de **franquicias establecidas para vehículos**, el beneficio es **personal e intransferible dentro del año siguiente a su importación**. En el evento de que se transfiera **antes del término**, el IVA **se causa y debe pagarse junto con los intereses moratorios** a que haya lugar, calculados según el **art. 634**, **incrementados en un 50%**.

**Ejemplo.** Vehículo importado con franquicia cuyo IVA habría sido de $40.000.000, transferido a los 8 meses:

1. IVA: **$40.000.000**
2. Intereses moratorios del art. 634
3. Incremento del **50%** sobre esos intereses

**Qué es intransferible.** El beneficio, no el carro: el vehículo se puede vender, pero la franquicia no viaja con él.

**Ojo:** el plazo es de **un año desde la importación**, no desde la venta ni desde el registro.""",
"ET-428", 2026, computos=[40000000])

add("¿Qué se considera industria básica para la importación temporal de maquinaria pesada?",
"""El literal e) del art. 428 del ET las enumera:

- **minería**;
- **hidrocarburos**;
- **química pesada**;
- **siderurgia**;
- **metalurgia extractiva**;
- **generación y transmisión de energía eléctrica**;
- **obtención, purificación y conducción de óxido de hidrógeno**.

Y aclara que el concepto de **maquinaria pesada incluye todos los elementos complementarios o accesorios** del equipo principal.

**Las dos condiciones del literal:**
1. que sea **importación temporal**;
2. que la maquinaria **no se produzca en el país**.

**Ejemplo.** Importación temporal de un equipo de perforación para minería que no se fabrica en Colombia: no causa IVA.

**Ojo:** si la maquinaria se produce en el país, el art. 482-1 impide aplicar la exclusión cuando el bien tiene producción nacional y está gravado.

**Y el art. 465** recuerda que el Ministerio de Minas y Energía fija los precios de los refinados para liquidar el IVA, con excepción de gasolina y ACPM, que están excluidos.""",
"ET-428", 2026, art="ET arts. 428, 465 y 482-1")

add("¿Cómo se acredita que un bien no tiene producción nacional?",
"""Con **certificación del Incomex**.

El art. 482-1 del ET: cuando en cualquier caso se requiera **certificación de la no existencia de producción nacional** para que no se cause el IVA en las importaciones, **dicha certificación deberá expedirse por parte del Incomex**.

**Cuándo se necesita.** Cuando se invoca una exclusión o exención de importación que depende de que el bien no se produzca en el país, como la del literal e) del art. 428 (maquinaria pesada para industrias básicas).

**La regla de fondo del mismo artículo:** no podrá aplicarse exención ni exclusión del IVA en importaciones de bienes **cuando tengan producción nacional y se encuentren gravados** con el impuesto.

**Ejemplo.** Importación de maquinaria que sí se fabrica en Colombia y está gravada: aunque se invoque el literal e), la exclusión no procede, y la certificación de Incomex no la salvaría porque el supuesto de hecho no se cumple.

**Ojo:** el parágrafo del artículo exceptúa algunos casos de esa limitación.""",
"ET-482-1", 2026, art="ET arts. 428 y 482-1")

add("Si dos sociedades se fusionan, ¿qué pasa con el IVA?",
"""Se aplican las mismas reglas de renta.

El art. 428-2 del ET: lo dispuesto en los **arts. 319, 319-3 y 319-5** del Estatuto **es igualmente válido en materia del impuesto sobre las ventas**.

**Qué significa.** La fusión y la escisión de sociedades tienen, para el IVA, el mismo tratamiento que les da el régimen de renta en esos artículos. Es una norma de remisión: no crea reglas propias de IVA, sino que traslada las de renta.

**Por qué importa.** En una fusión, los saldos, créditos y obligaciones tributarias no desaparecen: se trasladan según las reglas de esos artículos.

**Ejemplo.** Una sociedad absorbida con saldo a favor de IVA: el tratamiento de ese saldo en la fusionante se determina por remisión a los arts. 319, 319-3 y 319-5.

**Advertencia honesta:** el contenido de esos tres artículos **no forma parte de la fuente consultada**, así que aquí se explica la remisión, no el detalle de cada regla. Para aplicarla, hay que leerlos.""",
"ET-428-2", 2026, art="ET arts. 319, 319-3, 319-5 y 428-2")

add("¿En San Andrés se cobra IVA?",
"""**No se cobra impuesto nacional a las ventas.**

El art. 423 del ET: en la **Intendencia Especial de San Andrés y Providencia** **no se cobrará impuesto nacional a las ventas**.

**Qué implica.** Es una exclusión de carácter **territorial**: las operaciones realizadas en ese territorio no quedan gravadas con el IVA nacional.

**Ojo con el alcance.** El artículo es breve y se refiere al **impuesto nacional a las ventas**. No dice nada sobre impuestos departamentales o municipales, ni sobre el tratamiento de mercancías que salen de la isla hacia el continente.

**Ejemplo.** Venta de mercancía dentro de San Andrés: no se cobra IVA nacional.

**Cuidado:** si la mercancía se introduce al resto del territorio nacional, hay que revisar las reglas de importación (art. 428) y de causación (art. 429, literal d), porque ese traslado puede tener consecuencias tributarias que este artículo no regula.""",
"ET-423", 2026, art="ET arts. 423, 428 y 429")

add("Gané un premio internacional y lo traigo al país. ¿Paga IVA la importación?",
"""**No.** El art. 423-1 del ET: **no estará sometida al impuesto sobre las ventas** la importación de los **premios y distinciones obtenidos por colombianos** en concursos, reconocimientos o certámenes internacionales de carácter **científico, literario, periodístico, artístico y deportivo**.

**Tres condiciones:**
1. que el premio lo haya obtenido un **colombiano**;
2. que el certamen sea de carácter científico, literario, periodístico, artístico o deportivo, **reconocido por la respectiva entidad del Gobierno Nacional** a quien corresponda promocionar esas actividades en el país;
3. que tenga la **calificación favorable del Ministerio de Hacienda y Crédito Público**.

**Ejemplo.** Un investigador colombiano recibe un premio internacional reconocido y lo importa con la calificación del Ministerio de Hacienda: la importación no causa IVA.

**Ojo:** la calificación del Ministerio de Hacienda es un requisito, no un formalismo opcional. Sin ella, la exclusión no se acredita.""",
"ET-423-1", 2026)

add("Compré un tiquete aéreo internacional en el exterior para viajar desde Colombia. ¿Paga IVA?",
"""**Sí.** El art. 421-1 del ET: **también estarán sujetos al gravamen del IVA** los **tiquetes aéreos internacionales adquiridos en el exterior** para ser utilizados originando el viaje **en el territorio nacional**.

**Quién liquida y recauda.** El mismo artículo: corresponderá a la **compañía aérea**, **al momento de su utilización**, liquidar y efectuar el recaudo del impuesto **sobre la tarifa vigente en Colombia para la ruta indicada en el tiquete**.

**Qué evita.** Que comprar el tiquete fuera del país sirva para eludir el impuesto cuando el viaje se inicia en Colombia.

**Ejemplo.** Tiquete comprado en el exterior para un vuelo que sale de Bogotá: la aerolínea liquida el IVA al momento de la utilización, con la tarifa colombiana de esa ruta.

**Ojo:** el hecho se causa con la **utilización** del tiquete, no con su compra. Y la base es la del tiquete para la ruta indicada.

**Conexión:** el art. 431 regula la causación y la base del transporte internacional de pasajeros (50% en ida y regreso).""",
"ET-421-1", 2026, art="ET arts. 421-1 y 431")

add("Vendí un avión que era activo fijo. ¿Dónde acredito el pago del IVA?",
"""Ante la **Unidad Administrativa Especial Aeronáutica Civil**, en el momento del registro de la operación.

El art. 420-1 del ET: en las ventas de **aerodinos que tengan el carácter de activos fijos**, el pago del IVA **deberá acreditarse ante la Unidad Administrativa Especial Aeronáutica Civil**, en el momento del **registro de la operación**.

**Y hay un deber de reporte:** para el control del impuesto, la Aeronáutica Civil debe informar **dentro de los quince (15) primeros días de cada mes** a la Subdirección de Fiscalización de la DIAN las enajenaciones de aerodinos registradas el mes anterior, identificando:

- apellidos y nombre o razón social y **NIT de las partes** contratantes;
- el **monto de la operación**;
- el **valor del IVA generado**;
- los demás datos que el artículo indica.

**Por qué existe.** La venta de aerodinos es una excepción a la regla que excluye los activos fijos (art. 420, parágrafo 1), y el registro es el punto de control.

**Ejemplo.** Venta de aerodino por $800.000.000: IVA de $152.000.000 (19%), que se acredita ante la Aerocivil al registrar la operación.""",
"ET-420-1", 2026, art="ET arts. 420 y 420-1", computos=[pct(800000000, 19)])

add("¿Qué son los servicios intermedios de la producción para la devolución de IVA?",
"""Son los que se prestan a **sociedades de comercialización internacional**, y dan derecho a devolución bimestral si el bien final se exporta.

El art. 481 del ET, literal b), incluye entre los exentos con derecho a **devolución bimestral**: los bienes corporales muebles que se vendan en el país a **sociedades de comercialización internacional**, siempre que hayan de ser efectivamente exportados, directa o después de transformación, **así como los servicios intermedios de la producción que se presten a tales sociedades**, **siempre y cuando el bien final sea efectivamente exportado**.

**La condición es doble:** que el servicio se preste a una comercializadora internacional **y** que el bien final se exporte.

**Ejemplo.** Una empresa presta servicios de maquila a una comercializadora internacional que exporta el producto terminado: el servicio puede acceder a la devolución bimestral del IVA.

**Ojo:** si el bien final **no** se exporta, la condición falla y la devolución no procede. La exportación efectiva es el hecho que sostiene todo el beneficio.

**Y el art. 489** limita la devolución cuando en el bimestre se mezclan ingresos gravados con los del art. 481.""",
"ET-481", 2026, art="ET arts. 481 y 489")

add("Vendo artesanías a turistas extranjeros en Cartagena. ¿Puedo pedir devolución del IVA?",
"""**Sí, si el paquete lo vende una agencia u hotel inscrito en el registro nacional de turismo.**

El art. 481 del ET, literal d), incluye entre los exentos con derecho a devolución bimestral: los **servicios turísticos prestados a residentes en el exterior** que sean **utilizados en territorio colombiano**, **originados en paquetes vendidos por agencias, operadores u hoteles inscritos en el registro nacional de turismo**, según las funciones asignadas y conforme a la Ley 300 de 1996.

**Y una precisión valiosa:** en el caso de los **servicios hoteleros**, la exención rige **independientemente de que el responsable del pago sea el huésped no residente o la agencia de viaje**.

**Condiciones:**
1. destinatario: **residente en el exterior**;
2. servicio **utilizado en Colombia**;
3. origen: **paquete vendido** por agencia, operador u hotel **inscrito** en el registro nacional de turismo.

**Ejemplo.** Paquete turístico vendido por un hotel inscrito a un turista extranjero: puede acceder al beneficio del art. 481.

**Ojo:** la venta suelta de artesanías a un turista no es un "paquete turístico"; para ese caso hay que mirar otras reglas (art. 479 para exportaciones, por ejemplo).""",
"ET-481", 2026, art="ET arts. 479 y 481")

add("¿Quién puede solicitar la devolución bimestral del IVA?",
"""Solo quien cumpla **los dos filtros** del art. 489 del ET.

El artículo regula el descuento y la devolución bimestral **en las operaciones del art. 481** y precisa que habrá lugar a ella **únicamente cuando quien efectúe la operación se trate de un responsable del IVA** según lo establecido en ese artículo.

**Filtro 1: la operación.** Debe estar en la lista del art. 481:
a) bienes corporales muebles que se exporten;
b) ventas a sociedades de comercialización internacional y servicios intermedios de la producción;
c) servicios prestados en el país y utilizados exclusivamente en el exterior por personas sin negocios en Colombia;
d) servicios turísticos a residentes en el exterior.

**Filtro 2: el sujeto.** Debe ser **responsable del IVA**.

**Y una regla de proporción:** cuando el responsable tenga saldo a favor en el bimestre y en ese período haya generado **ingresos gravados y de los que trata el art. 481**, la devolución se limita conforme a la proporción que el artículo establece.

**Ejemplo.** Exportador que solo tuvo ingresos del art. 481 en el bimestre: el saldo a favor es devolvible. Si además vendió en el mercado interno al 19%, debe prorratear.""",
"ET-489", 2026, art="ET arts. 481 y 489")

add("¿La venta de bienes de exportación a una comercializadora internacional paga IVA?",
"""**Está exenta**, si los bienes se exportan efectivamente.

El art. 479 del ET: también se encuentran exentos del impuesto **los bienes corporales muebles que se exporten** y **la venta en el país de bienes de exportación a sociedades de comercialización internacional**, siempre que hayan de ser **efectivamente exportados**.

**Qué significa "exento" aquí.** Se factura a tarifa 0% y se conserva el derecho a **devolución bimestral** del art. 481, literal b), que incluye esos bienes y los servicios intermedios de la producción.

**La condición decisiva.** La exportación efectiva: si el bien no sale del país, la exención no se sostiene y el impuesto se causa.

**Ejemplo.** Venta de $200.000.000 a una comercializadora internacional para exportación: se factura sin IVA, y el IVA de las compras destinadas a esa operación puede solicitarse en devolución conforme a los arts. 481 y 489.

**Ojo:** la exención cubre la venta a la comercializadora, no la venta final de la comercializadora en el exterior, que tiene su propia regla.""",
"ET-479", 2026, art="ET arts. 479, 481 y 489", computos=[200000000])
