# -*- coding: utf-8 -*-
"""Lote 3: IVA - tarifas, excluidos y exentos (30 ejemplos)."""
from common import ex, uvt, pct, money

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Cuál es la tarifa general del IVA y a dónde va un punto del recaudo?",
"""La tarifa general es del **19%** (art. 468 del ET), salvo las excepciones de ese mismo título.

El artículo agrega un destino específico: **a partir del año gravable 2017**, del recaudo del IVA **un (1) punto** se destina así:

a) **0,5 puntos** a la financiación del aseguramiento en el marco del Sistema General de Seguridad Social en Salud;
b) **0,5 puntos** a la financiación de la educación, y de ese recaudo el **40%** se destina a la financiación de la Educación Superior Pública.

**Ejemplo.** Si en un período se recaudan $100.000.000 de IVA:

1. Punto destinado: 1% = $1.000.000
2. Salud (0,5 puntos): $500.000
3. Educación (0,5 puntos): $500.000
4. De esos $500.000 de educación, el 40% a Educación Superior Pública: $200.000

Es una norma de destinación del recaudo, no una tarifa distinta para el contribuyente.""",
"ET-468", 2026, computos=[pct(100000000, 1), pct(1000000, 50), pct(500000, 40)])

add("¿Todas las ventas en Colombia pagan IVA al 19%?",
"""**No.** El 19% es la regla general del art. 468 del ET, pero el mismo artículo lo dice "salvo las excepciones contempladas en este título".

En la práctica hay cuatro situaciones distintas:

1. **Tarifa general 19%** (art. 468): la regla.
2. **Tarifa del 5%** para bienes listados (art. 468-1) y servicios listados (art. 468-3).
3. **Exentos** (art. 477 y siguientes): están dentro del IVA con tarifa 0% y dan derecho a compensación y devolución.
4. **Excluidos** (art. 424 para bienes, art. 476 para servicios): están fuera del impuesto y no lo causan.

**Por qué la diferencia importa.** Exento y excluido no son sinónimos. El excluido no genera IVA ni da derecho a descontar el IVA de sus compras; el exento sí permite acceso a devolución en los casos del art. 481.

Para saber cuál aplica a su producto hay que buscarlo en la lista correspondiente: no basta con el art. 468.""",
"ET-468", 2026, art="ET arts. 424, 468, 468-1, 476 y 477")

add("Vendí café tostado por $10.000.000. ¿Qué tarifa de IVA aplica?",
"""El **5%**, si el café está en la lista del art. 468-1 del ET.

Ese artículo gravó con la tarifa del cinco por ciento (5%) una lista de bienes identificados por subpartida arancelaria. La primera entrada es **09.01: café, incluso tostado o descafeinado, cáscara y cascarilla de café, sucedáneos del café que contengan café en cualquier proporción**, con excepción de la subpartida 09.01.11.

**Cálculo.**

1. Base: $10.000.000
2. Tarifa 5% (art. 468-1)
3. IVA: $10.000.000 × 0,05 = **$500.000**

**Dos advertencias:**
- la lista se maneja por **subpartida arancelaria**, así que hay que confirmar la del producto concreto;
- el café excluido de la lista (subpartida 09.01.11) no queda al 5%.

Y recuerde que el 5% es una tarifa reducida, no una exclusión: el bien sigue gravado.""",
"ET-468-1", 2026, computos=[pct(10000000, 5)])

add("Vendí arroz para uso industrial. ¿Paga IVA al 19%?",
"""**No: al 5%**, si es arroz para uso industrial.

El art. 468-1 del ET incluye en la lista del 5% la partida **10.06: arroz para uso industrial**. Fíjese en la precisión: la lista dice "para uso industrial", no arroz en general.

**Cálculo.** Venta de $20.000.000:

1. Base: $20.000.000
2. Tarifa 5% (art. 468-1)
3. IVA: $20.000.000 × 0,05 = **$1.000.000**

**Contraste.** Si el arroz no es para uso industrial, hay que mirar si está en otra entrada de la lista o si cae en la tarifa general del 19% del art. 468.

**Cómo verificar.** La lista del art. 468-1 usa subpartidas arancelarias; la entrada 10.06 es la que sirve para arroz. Confirmar la subpartida del producto es lo que evita aplicar mal la tarifa.""",
"ET-468-1", 2026, computos=[pct(20000000, 5)])

add("¿El azúcar paga IVA al 5%?",
"""**Sí, con una excepción.** El art. 468-1 del ET incluye en la lista del 5% la partida **17.01: azúcar de caña o de remolacha y sacarosa químicamente pura, en estado sólido**, **excepto la de la subpartida 17.01.13.00.00**.

**Cálculo.** Venta de azúcar de la partida 17.01 (distinta de la exceptuada) por $5.000.000:

1. Base: $5.000.000
2. Tarifa 5% (art. 468-1)
3. IVA: $5.000.000 × 0,05 = **$250.000**

**La excepción importa.** Si su producto cae en la subpartida 17.01.13.00.00, no aplica el 5% de esa entrada y hay que revisar si está en otra lista o si va al 19% general del art. 468.

**También está en la lista** la partida 17.03 (melaza procedente de la extracción o refinado del azúcar), con su propio tratamiento.

Por eso, para estos bienes la respuesta nunca es "el azúcar paga X": es "esta subpartida paga X".""",
"ET-468-1", 2026, computos=[pct(5000000, 5)])

add("¿La canasta familiar paga IVA al 5% o está excluida?",
"""**Depende del bien, y no hay una sola respuesta.** La canasta familiar se reparte entre tres regímenes distintos:

1. **Excluidos del IVA** (art. 424): por ejemplo, animales vivos de la especie porcina (01.03), papas frescas (07.01) y tomates frescos (07.02). No causan el impuesto.
2. **Tarifa del 5%** (art. 468-1): por ejemplo, café (09.01), arroz para uso industrial (10.06), azúcar (17.01, con excepción).
3. **Exentos** (art. 477): por ejemplo, carne de bovino (02.01 y 02.02) y leche sin concentrar (04.01). Están gravados a tarifa 0% y dan derecho a compensación y devolución.

**Por qué no se puede generalizar.** El legislador no trató la canasta como un bloque: la identificó por subpartida arancelaria en cada lista.

**Consecuencia práctica.** Para saber qué aplica a su producto hay que ubicar la subpartida y buscarla en los arts. 424, 468-1 y 477, en ese orden. Y ojo: "excluido" y "exento" tienen efectos distintos en el IVA descontable.""",
"ET-424", 2026, art="ET arts. 424, 468-1 y 477")

add("¿Los animales vivos de cría que vendo causan IVA?",
"""**No, si son de la especie porcina.** El art. 424 del ET incluye entre los bienes **excluidos** del impuesto la partida **01.03: animales vivos de la especie porcina**.

El mismo artículo excluye también:
- **01.04**: animales vivos de las especies ovina o caprina;
- **01.05**: gallos, gallinas, patos, gansos, pavos y pintadas de especies domésticas, vivos;
- **01.06**: los demás animales vivos, **excepto los animales domésticos de compañía**.

**Qué significa excluido.** La venta o importación **no causa** el impuesto. No es una tarifa del 0%: es ausencia de hecho generador.

**Consecuencia en el IVA descontable.** Al no ser operación gravada, el IVA de las compras destinadas a esa actividad no es descontable en los términos del art. 485, salvo el cálculo proporcional del art. 490 cuando haya operaciones mixtas.

**Ojo con la excepción del 01.06:** los animales domésticos de compañía quedan por fuera de la exclusión.""",
"ET-424", 2026, art="ET arts. 424, 485 y 490")

add("Vendo papas y tomates frescos en la plaza. ¿Cobro IVA?",
"""**No.** El art. 424 del ET excluye expresamente:

- **07.01: papas (patatas) frescas o refrigeradas**;
- **07.02: tomates frescos o refrigerados**.

Son bienes **excluidos**: su venta no causa el impuesto.

**Diferencia con exento.** Un bien excluido no está dentro del IVA; uno exento sí, a tarifa 0%. En la práctica, para su venta el resultado es que no cobra IVA, pero el efecto sobre el IVA de sus compras es distinto: el excluido no genera derecho a descuento (art. 485), mientras que el exento puede dar lugar a devolución en los casos del art. 481.

**Ojo con la presentación.** La exclusión cubre el producto **fresco o refrigerado** en esas partidas. Si usted vende papas procesadas, congeladas o preparadas, ya no es la misma partida y hay que revisar si está en otra lista o si va al 19% del art. 468.""",
"ET-424", 2026, art="ET arts. 424, 468 y 481")

add("¿Qué diferencia hay entre un bien excluido y un bien exento de IVA?",
"""Son figuras distintas, y la diferencia tiene efectos prácticos.

**Excluido** (art. 424 para bienes, art. 476 para servicios): el bien o servicio está **fuera** del impuesto. No se causa IVA, no se factura IVA y no hay tarifa, ni siquiera 0%.

**Exento** (art. 477 y siguientes): el bien **está dentro** del impuesto, pero con tarifa 0%. Se factura con IVA a la tarifa del 0%.

**Consecuencias:**

| Aspecto | Excluido | Exento |
|---|---|---|
| ¿Causa IVA? | No | Sí, a tarifa 0% |
| ¿Da derecho a devolución? | No | Sí, en los casos del art. 481 |
| ¿Se reporta como operación gravada? | No | Sí, a tarifa 0% |

**Ejemplo de cada uno:** la papa fresca es excluida (art. 424); la leche sin concentrar es exenta (art. 477).

**Por qué importa.** Un responsable que solo vende excluidos no tiene operaciones gravadas; uno que vende exentos sí las tiene a tarifa 0%, y eso cambia el manejo del IVA descontable y de los saldos a favor (arts. 485, 489 y 490).""",
"ET-424", 2026, art="ET arts. 424, 477, 481 y 485")

add("Tengo un restaurante. ¿La venta de comida es venta de bienes o prestación de servicio?",
"""Para el IVA **se entiende prestación de servicio**.

El art. 426 del ET: cuando en un establecimiento de comercio se realizan actividades de **expendio de comidas y bebidas preparadas** en restaurantes, cafeterías, autoservicios, heladerías, fruterías, pastelerías y panaderías, para consumo en el lugar, para llevar o a domicilio, y los servicios de alimentación bajo contrato incluido el catering, **se entenderá que la venta se hace como servicio**.

Lo mismo aplica al expendio de comidas y bebidas alcohólicas para consumo dentro de bares, tabernas y discotecas.

**Por qué importa la calificación.** Cambia el régimen aplicable: no es la venta de un bien corporal mueble, sino un servicio. Eso afecta la causación (art. 429, literal c) y el análisis de exclusiones del art. 476, que es la lista de servicios exceptuados.

**Consecuencia.** No se puede tratar la comida preparada como si fuera la venta del insumo: la ley la califica como servicio.""",
"ET-426", 2026, art="ET arts. 426, 429 y 476")

add("¿Los seguros de vida pagan IVA?",
"""**No.** El art. 427 del ET dispone que **no son objeto del impuesto** las pólizas de seguros de vida en los ramos de **vida individual, colectivo, grupo y accidentes personales** de que trata la Sección II del Capítulo III del Título 5 del Libro 4 del Código de Comercio.

También excluye:
- las pólizas que cubran **enfermedades catastróficas** que corresponda contratar a las EPS cuando sea necesario;
- las pólizas de **seguros de educación** (preescolar, primaria, media o intermedia, superior y especial), nacionales o extranjeras;
- y las demás que el artículo enumera.

**Ojo con la distinción.** Esto es distinto de los **planes de medicina prepagada**, que están gravados al **5%** por el numeral 3 del art. 468-3. Un seguro de vida no es un plan de medicina prepagada, y su tratamiento fiscal tampoco.

**Causación.** Para los seguros que sí están gravados, el art. 433 la fija en el momento en que la compañía conoce la emisión de la póliza en su sede principal.""",
"ET-427", 2026, art="ET arts. 427, 433 y 468-3")

add("Importé armas para la defensa nacional. ¿Pagan IVA?",
"""**No.** El literal d) del art. 428 del ET incluye entre las importaciones que **no causan** el impuesto: **las importaciones de armas y municiones que se hagan para la defensa nacional**.

**Requisito clave:** que el destino sea la defensa nacional. No es una exclusión general para armas.

**Otros casos del art. 428 que conviene conocer:**
- la introducción de materias que van a ser transformadas en el plan importación-exportación (literal b);
- los artículos destinados al servicio oficial de misiones y agentes diplomáticos o consulares extranjeros amparados por privilegios, con base en reciprocidad (literal c);
- la importación temporal de maquinaria pesada para industrias básicas, cuando esa maquinaria no se produzca en el país (literal e).

**Ojo con el literal c:** la franquicia para vehículos es **personal e intransferible** dentro del año siguiente a la importación. Si se transfiere antes, el IVA se causa y se paga con intereses moratorios, calculados según el art. 634 e incrementados en un 50%.""",
"ET-428", 2026)

add("Un diplomático importa su menaje. ¿Causa IVA?",
"""**No**, si está amparado por privilegios y hay reciprocidad.

El literal c) del art. 428 del ET incluye entre las importaciones que no causan el impuesto: la introducción de artículos con destino al **servicio oficial de la misión** y de los **agentes diplomáticos o consulares extranjeros** y de misiones técnicas extranjeras, que se encuentren amparados por privilegios o prerrogativas **de acuerdo con disposiciones legales sobre reciprocidad diplomática**.

**La condición de reciprocidad es sustantiva:** no basta la calidad de diplomático, hay que estar dentro del marco de reciprocidad.

**Cuidado con los vehículos.** El mismo literal advierte que, en las franquicias para vehículos, el beneficio es **personal e intransferible dentro del año siguiente a su importación**. Si el vehículo se transfiere antes de ese plazo, **el IVA se causa y debe pagarse junto con intereses moratorios**, calculados conforme al art. 634 e incrementados en un 50%.

Ese es el punto donde más se pierde el beneficio: la exclusión existe, pero se rompe con la transferencia anticipada.""",
"ET-428", 2026)

add("Importé maquinaria pesada temporalmente para minería. ¿Paga IVA?",
"""**No**, si se cumplen las condiciones del literal e) del art. 428 del ET.

Ese literal excluye la **importación temporal de maquinaria pesada para industrias básicas**, siempre que **esa maquinaria no se produzca en el país**. Considera industrias básicas: minería, hidrocarburos, química pesada, siderurgia, metalurgia extractiva, generación y transmisión de energía eléctrica, y obtención, purificación y conducción de óxido de hidrógeno.

Además, el concepto de maquinaria pesada **incluye todos los elementos complementarios o accesorios del equipo principal**.

**Dos condiciones que hay que poder acreditar:**
1. que sea importación **temporal**;
2. que la maquinaria **no se produzca en el país**.

**Relación con el art. 482-1.** Ese artículo limita las exenciones y exclusiones en importación cuando el bien tiene producción nacional y está gravado: en ese caso no se puede aplicar la exclusión. Es la misma lógica del literal e).""",
"ET-428", 2026, art="ET arts. 428 y 482-1")

add("¿Una universidad que importa equipos para investigación paga IVA?",
"""**No, si cumple los requisitos del art. 428-1 del ET.**

Ese artículo declara **exentos** del IVA los equipos y elementos que importen:
- los **centros de investigación o desarrollo tecnológico** reconocidos por Colciencias;
- las **instituciones de educación** básica primaria, secundaria, media o superior reconocidas por el Ministerio de Educación Nacional;

siempre que estén **destinados al desarrollo de proyectos calificados como de carácter científico, tecnológico o de innovación**, según los criterios y condiciones del Consejo Nacional de Beneficios Tributarios en Ciencia, Tecnología e Innovación.

**Tres condiciones, no una:** (1) sujeto calificado, (2) destino a un proyecto calificado, (3) calificación del proyecto por la instancia correspondiente.

**Ojo con la figura.** Aquí la norma habla de **exentos**, no de excluidos. La diferencia práctica está en el tratamiento del IVA descontable y en la posibilidad de devolución del art. 481.

**Y revise el art. 482-1:** la exclusión o exención no aplica cuando el bien tiene producción nacional y está gravado.""",
"ET-428-1", 2026, art="ET arts. 428-1, 481 y 482-1")

add("¿Los servicios médicos pagan IVA?",
"""**No.** El numeral 1 del art. 476 del ET exceptúa del impuesto los **servicios médicos, odontológicos, hospitalarios, clínicos y de laboratorio, para la salud humana**.

Son servicios **excluidos**: no se causa IVA.

**Compare con dos figuras vecinas que sí están gravadas:**
- los **planes de medicina prepagada** y complementarios, las pólizas de cirugía y hospitalización y los seguros de servicios de salud están al **5%** (numeral 3 del art. 468-3);
- los **seguros integrales de salud** prestados por IPS, que comprenden hospitalización, radiología, medicamentos, exámenes y laboratorio, tienen retención del **2%** sobre el pago (art. 392).

**Consecuencia para el IVA descontable.** Si presta servicios excluidos, el IVA de sus compras no es descontable (art. 485); si tiene operaciones mixtas, aplica la imputación proporcional del art. 490.

**Ojo:** la exclusión cubre servicios **para la salud humana**. Un servicio veterinario no entra por ese numeral.""",
"ET-476", 2026, art="ET arts. 392, 468-3, 476 y 485")

add("¿La matrícula de un colegio paga IVA?",
"""**No.** El numeral 5 del art. 476 del ET exceptúa del impuesto los **servicios de educación** prestados por establecimientos de educación **preescolar, primaria, media e intermedia, superior y especial o no formal, reconocidos como tales por el Gobierno nacional**, y los servicios de educación prestados por personas naturales a dichos establecimientos.

**La condición es el reconocimiento.** No es "toda enseñanza" la que queda excluida: la norma exige que el establecimiento esté reconocido por el Gobierno nacional.

**Ojo con la numeración.** El art. 476 ha tenido modificaciones y adiciones, y su lista se ha renumerado. En el texto consultado, el numeral 6 se refiere a **servicios de educación virtual para el desarrollo de contenidos digitales**, con reglamentación del Ministerio de las TIC. Son figuras distintas: no confunda educación presencial reconocida con contenidos digitales.

**Efecto en el IVA descontable.** Al ser servicio excluido, el IVA de sus compras no es descontable; si hay operaciones mixtas, aplique el art. 490.""",
"ET-476", 2026, art="ET arts. 476 y 490")

add("Mi servicio no aparece en la lista del art. 476. ¿Eso significa que no paga IVA?",
"""**No: significa lo contrario.** Si el servicio no está en la lista de exceptuados del art. 476, queda **gravado**.

La mecánica del IVA es así: el literal c) del art. 420 grava la prestación de servicios en el territorio nacional **"con excepción de los expresamente excluidos"**. La regla es el gravamen; la excepción es la lista.

**Cómo razonar un caso:**
1. ¿Es un servicio prestado en Colombia o desde el exterior con destinatario en Colombia? (art. 420, literales c y parágrafo 3)
2. ¿Está en la lista del art. 476? Si sí, excluido.
3. ¿Está en el art. 468-3 con tarifa del 5%? Si sí, tarifa reducida.
4. Si no está en ninguna: tarifa general del 19% (art. 468).

**Error frecuente.** Buscar la actividad en la lista, no encontrarla y concluir que no hay IVA. La conclusión correcta es la inversa.

**Advertencia.** Las listas cambian por reformas; verifique la versión vigente del art. 476 antes de facturar.""",
"ET-476", 2026, art="ET arts. 420, 468, 468-3 y 476")

add("¿La carne de res paga IVA?",
"""**Está exenta.** El art. 477 del ET incluye en la lista de bienes exentos, con derecho a compensación y devolución:

- **02.01: carne de animales de la especie bovina, fresca o refrigerada**;
- **02.02: carne de animales de la especie bovina, congelada**;
- **02.03: carne de las especies porcina**, fresca, refrigerada o congelada;
- **02.04: carne de las especies ovina o caprina**;
- **02.06 y 02.07: despojos comestibles y carne de aves**, entre otras.

**Exento no es excluido.** La carne está dentro del IVA a tarifa 0%, y eso le da derecho a compensación y devolución en los términos del art. 481 y del art. 489.

**Quién es productor.** Para estos bienes, el art. 440 del ET precisa que, en relación con las carnes, es productor el **dueño de los bienes que los sacrifique o los haga sacrificar**.

**Ojo con la partida.** La exención se define por subpartida arancelaria; un producto cárnico procesado puede estar en otra partida y tener otro tratamiento.""",
"ET-477", 2026, art="ET arts. 440, 477 y 481")

add("¿La leche paga IVA?",
"""**Está exenta**, no gravada al 19%.

El art. 477 del ET incluye en la lista de exentos:
- **04.01: leche y nata (crema), sin concentrar, sin adición de azúcar ni otro edulcorante**;
- **04.02: leche y nata concentradas o con adición de azúcar u otro edulcorante**;
- **04.06.10.00.00: queso fresco (sin madurar)**, incluido el lactosuero.

**Quién es productor.** El art. 440 del ET precisa que, en relación con la leche, se considera productor el **ganadero productor**.

**Qué implica "exento".** Se factura a tarifa 0%, se reporta como operación gravada a esa tarifa y da derecho a compensación y devolución en los casos del art. 481 y del art. 489.

**Diferencia con el art. 424.** Ese otro artículo excluye del impuesto, entre otros, **04.04.90.00.00 (productos constituidos por los componentes naturales de la leche)** y **04.09 (miel natural)**. Excluido y exento vuelven a ser figuras distintas: el excluido no causa, el exento causa a 0%.""",
"ET-477", 2026, art="ET arts. 424, 440 y 477")

add("Vendo libros. ¿Pagan IVA?",
"""**Están exentos**, si son libros y revistas de carácter **científico y cultural** según calificación del Gobierno nacional.

El art. 478 del ET: están exentos del IVA los libros y revistas de carácter científico y cultural, **según calificación que hará el Gobierno nacional**. Y con el fin de estimular la creación, circulación y preservación del patrimonio cultural musical, también se entienden exentas las **obras musicales**, incluidas composiciones, partituras, arreglos, fonogramas originales y demás expresiones creativas musicales, **en formato físico o digital**.

**La condición es la calificación.** La exención no cubre cualquier publicación: el artículo remite a la calificación oficial. Por eso no todo libro impreso entra automáticamente.

**Efecto.** Al ser exentos, dan derecho a compensación y devolución en los términos del art. 481 y del art. 489.

**Ojo con la partida.** El art. 477 tiene entradas propias para ciertos bienes; el art. 478 se ocupa específicamente de libros, revistas y obras musicales.""",
"ET-478", 2026, art="ET arts. 478, 481 y 489")

add("¿Las exportaciones pagan IVA?",
"""**No: son exentas.** El art. 479 del ET: también se encuentran exentos del impuesto **los bienes corporales muebles que se exporten**.

El mismo artículo extiende la exención a:
- el **servicio de reencauche**;
- los **servicios de reparación a embarcaciones marítimas y aerodinos** de bandera o matrícula extranjera;
- la **venta en el país de bienes de exportación a sociedades de comercialización internacional**, siempre que hayan de ser efectivamente exportados.

**Exento, no excluido.** Eso importa: las exportaciones son operaciones gravadas a tarifa 0% y por eso **conservan el derecho a devolución bimestral** del art. 481, literal a).

**Ejemplo.** Exportación de mercancía por $50.000.000: se factura con IVA a tarifa 0%, no se cobra impuesto y el IVA de las compras destinadas a esa exportación puede solicitarse en devolución conforme a los arts. 481 y 489.

**Condición:** que la exportación se acredite; si el bien no sale efectivamente, la exención no se sostiene.""",
"ET-479", 2026, art="ET arts. 479, 481 y 489")

add("Doné equipos a un hospital público desde el exterior. ¿La importación paga IVA?",
"""**No**, si se cumplen las condiciones del art. 480 del ET.

Ese artículo excluye del IVA las **importaciones de bienes y equipos destinados al deporte, a la salud, a la investigación científica y tecnológica y a la educación**, **donados a favor de entidades oficiales o sin ánimo de lucro**, por personas o entidades nacionales o por entidades, personas o gobiernos extranjeros, **siempre que obtengan calificación favorable en el comité previsto en el art. 362**.

**Tres condiciones:**
1. destino a deporte, salud, investigación o educación;
2. donación a entidad oficial o sin ánimo de lucro;
3. calificación favorable del comité del art. 362.

**También excluye** las importaciones de bienes y equipos para la **seguridad nacional** con destino a la Fuerza Pública, y las que se hagan en desarrollo de convenios, tratados o proyectos de cooperación donados al Gobierno Nacional o a entidades públicas del orden nacional.

**Excepción del parágrafo:** la calificación no se aplica para las **entidades oficiales**.

**Ojo:** la norma habla de **excluidas**, no de exentas.""",
"ET-480", 2026, art="ET arts. 362 y 480")

add("¿Qué bienes exentos dan derecho a devolución bimestral del IVA?",
"""El art. 481 del ET es taxativo: **únicamente** conservan la calidad de bienes y servicios exentos **con derecho a devolución bimestral**:

a) los **bienes corporales muebles que se exporten**;
b) los bienes corporales muebles que se **vendan en el país a sociedades de comercialización internacional**, siempre que hayan de ser efectivamente exportados, directa o después de transformación, y los **servicios intermedios de la producción** prestados a esas sociedades, si el bien final se exporta;
c) los **servicios prestados en el país y utilizados exclusivamente en el exterior** por empresas o personas sin negocios o actividades en Colombia, con los requisitos del reglamento;
d) los **servicios turísticos** prestados a residentes en el exterior y utilizados en Colombia, originados en paquetes vendidos por agencias, operadores u hoteles inscritos en el registro nacional de turismo.

**Consecuencia.** No todo bien exento del art. 477 tiene devolución bimestral: solo los de esta lista. Los demás exentos dan derecho a compensación, pero no a ese mecanismo.

**Conexión:** el art. 489 regula el descuento y devolución bimestral en estas operaciones.""",
"ET-481", 2026, art="ET arts. 481 y 489")

add("Mi empresa está exenta de impuestos por una ley especial. ¿También queda exenta de IVA?",
"""**No.** El art. 482 del ET es directo: las personas declaradas por ley exentas de pagar **impuestos nacionales, departamentales o municipales** **no están exentas del impuesto sobre las ventas**.

**Por qué.** La exención de una ley especial suele referirse a impuestos de renta, predial o industria y comercio, no al IVA, que es un impuesto indirecto que se traslada al consumidor.

**Ejemplo.** Una entidad con exención legal de renta que vende bienes gravados debe facturar IVA al 19% (art. 468, 2026) y responder como responsable si cumple las condiciones del art. 437.

**Dónde sí hay exenciones de IVA.** En las listas específicas: bienes excluidos (art. 424), servicios exceptuados (art. 476), bienes exentos (art. 477) y las importaciones del art. 428 y del art. 480.

**Conclusión práctica.** La exención de otros impuestos no se extiende al IVA por analogía.""",
"ET-482", 2026, art="ET arts. 424, 428, 476, 477 y 482")

add("¿Puedo importar sin IVA un bien que también se produce en Colombia?",
"""**En principio no.** El art. 482-1 del ET limita las exenciones y exclusiones en importación: **no podrá aplicarse exención ni exclusión del IVA en las importaciones de bienes cuando tengan producción nacional y se encuentren gravados** con el impuesto sobre las ventas.

**Qué busca.** Evitar que se importe libre de IVA un bien que la industria nacional produce y que, vendido aquí, sí paga el impuesto.

**Certificación.** Cuando se requiera certificar la **no existencia de producción nacional** para que no se cause el IVA en la importación, esa certificación debe expedirse por el **Incomex**.

**Parágrafo.** El propio artículo exceptúa algunos casos de esa limitación; hay que revisar el parágrafo para el bien concreto.

**Relación con el art. 428.** Varias exclusiones de importación (por ejemplo, la maquinaria pesada del literal e) exigen que el bien **no se produzca en el país**. El art. 482-1 es la regla general detrás de esas condiciones.""",
"ET-482-1", 2026, art="ET arts. 428 y 482-1")

add("Vendí café por $10.000.000 y arroz industrial por $20.000.000. ¿Cómo liquido el IVA del período?",
"""Ambos al **5%** (art. 468-1 del ET), no al 19%.

**Cálculo.**

1. Café (partida 09.01): $10.000.000 × 5% = **$500.000**
2. Arroz para uso industrial (partida 10.06): $20.000.000 × 5% = **$1.000.000**
3. IVA generado total: $500.000 + $1.000.000 = **$1.500.000**

**Si tuviera IVA descontable**, el impuesto a pagar se determina por la diferencia entre el IVA generado y los descontables legalmente autorizados (art. 483, literal a). Por ejemplo, con $300.000 de IVA descontable: $1.500.000 − $300.000 = **$1.200.000** a pagar.

**Advertencia sobre las tarifas.** El 5% del art. 468-1 aplica a los bienes de su lista por subpartida arancelaria. Si un producto no está en esa lista, vuelve al 19% del art. 468. No se puede aplicar el 5% "porque es alimento".""",
"ET-468-1", 2026, art="ET arts. 468, 468-1 y 483", computos=[pct(10000000, 5), pct(20000000, 5), pct(10000000, 5) + pct(20000000, 5)])

add("¿El seguro agropecuario paga IVA al 19%?",
"""**No: al 5%.** El numeral 2 del art. 468-3 del ET incluye el **seguro agropecuario** entre los servicios gravados con la tarifa del cinco por ciento (5%), desde el 1 de enero de 2013.

**Cálculo.** Prima de $2.400.000:

1. Base: $2.400.000
2. Tarifa 5% (art. 468-3)
3. IVA: $2.400.000 × 0,05 = **$120.000**

**Otros servicios del mismo artículo al 5%:**
- almacenamiento de productos agrícolas en almacenes generales de depósito y comisiones de negociaciones agropecuarias en bolsas (numeral 1);
- planes de medicina prepagada y pólizas de salud (numeral 3);
- vigilancia, aseo y temporales de empleo con personas con discapacidad, en las condiciones del numeral 4;
- tiquetes aéreos de pasajeros, servicios conexos y tarifa administrativa (numeral 5).

**Ojo:** el 5% es tarifa reducida, no exclusión. El servicio sigue gravado y da lugar a IVA descontable.""",
"ET-468-3", 2026, computos=[pct(2400000, 5)])

add("¿Los tiquetes aéreos nacionales pagan IVA al 5%?",
"""Los **tiquetes aéreos de pasajeros, los servicios conexos y la tarifa administrativa** asociada a su comercialización están en el numeral 5 del art. 468-3 del ET, gravados al **5%**.

**Cálculo.** Tiquete de $800.000:

1. Base: $800.000
2. Tarifa 5% (art. 468-3, numeral 5)
3. IVA: $800.000 × 0,05 = **$40.000**

**Dos advertencias importantes:**

1. **Hay exclusiones que pueden dejarlo sin IVA.** El art. 476 exceptúa, por ejemplo, el **transporte público terrestre, fluvial y marítimo de personas** y el transporte de carga (numeral 9), y el **transporte aéreo nacional de pasajeros en rutas donde no exista transporte terrestre organizado** (numeral 10). Si su tiquete cae en una exclusión, no hay 5%: no hay IVA.
2. **No confunda con el transporte internacional.** Ese tiene reglas propias de causación y base en los arts. 431 y 461.

Verifique primero la exclusión, y solo después aplique el 5%.""",
"ET-468-3", 2026, art="ET arts. 468-3, 476 y 481", computos=[pct(800000, 5)])

add("¿El almacenamiento de productos agrícolas paga IVA?",
"""**Sí, al 5%**, si se presta en las condiciones del numeral 1 del art. 468-3 del ET.

Ese numeral grava con el **cinco por ciento (5%)**: el **almacenamiento de productos agrícolas en almacenes generales de depósito** y las **comisiones directamente relacionadas con negociaciones de productos de origen agropecuario** que se realicen a través de **bolsas de productos agropecuarios legalmente constituidas**.

**Cálculo.** Servicio de almacenamiento por $3.000.000:

1. Base: $3.000.000
2. Tarifa 5%
3. IVA: $3.000.000 × 0,05 = **$150.000**

**Dos condiciones:** que el almacén sea **general de depósito**, y que las comisiones se realicen a través de **bolsas legalmente constituidas**. Un depósito común que no tenga esa naturaleza no entra en el numeral.

**Ojo:** si el servicio no cumple esas condiciones, no aplica el 5% y hay que revisar la tarifa general del art. 468 o alguna exclusión del art. 476.""",
"ET-468-3", 2026, computos=[pct(3000000, 5)])

add("Contrato de vigilancia con personas con discapacidad: ¿qué tarifa y qué base?",
"""El numeral 4 del art. 468-3 del ET gravó con el **5%** los servicios de **vigilancia, supervisión, conserjería, aseo y temporales de empleo** prestados por personas jurídicas constituidas bajo las formas del numeral 1 del art. 19 del ET, **vigiladas por la Superintendencia de Economía Solidaria**, cuyo objeto social exclusivo sea la prestación de esos servicios autorizados, **siempre que se presten mediante personas con discapacidad física o mental** en grados que permitan un adecuado desempeño, y que la entidad cumpla todas las obligaciones laborales y de seguridad social.

La discapacidad debe estar **certificada por la Junta Regional y Nacional de Invalidez** del Ministerio de Trabajo.

**La base es especial:** el mismo numeral dispone que la base del cálculo es **la parte correspondiente al AIU**.

**Ejemplo.** Contrato de $120.000.000 con AIU del 10%:

1. Base (AIU): $12.000.000
2. Tarifa 5%
3. IVA: $12.000.000 × 0,05 = **$600.000**

Y los prestadores tienen derecho a impuestos descontables **hasta la tarifa allí prevista**.""",
"ET-468-3", 2026, computos=[pct(12000000, 5)])

add("Tomé un seguro en el exterior para mi mercancía en Colombia. ¿Paga IVA?",
"""**Sí, a la tarifa general**, salvo que ya esté gravado en el país de origen.

El art. 476-1 del ET: los seguros tomados en el exterior para amparar **riesgos de transporte, barcos, aeronaves y vehículos matriculados en Colombia**, así como **bienes situados en territorio nacional** y los seguros adquiridos en el exterior por la Ley 1328 de 2009, están gravados **a la tarifa general** cuando **no se encuentren gravados con este impuesto en el país de origen**.

**Si en el país de origen hay IVA a tarifa menor**, se causa el impuesto por la **diferencia** entre la tarifa colombiana y la de ese país.

**Ejemplo.** Prima de $4.000.000 tomada en un país donde no hay IVA sobre seguros:

1. Base: $4.000.000
2. Tarifa general 2026 (art. 468): 19%
3. IVA: **$760.000**

**Excepciones del mismo artículo:** los seguros de **casco, accidentes y responsabilidad a terceros de naves o aeronaves destinadas al transporte internacional de mercancías**, y los contratados por el Fondo de Solidaridad y Garantía de la Ley 100, **no están gravados**, se tomen en el país o en el exterior.""",
"ET-476-1", 2026, art="ET arts. 468 y 476-1", computos=[pct(4000000, 19)])

add("¿Los servicios de conexión a internet de estrato 3 pagan IVA?",
"""**No.** El numeral 7 del art. 476 del ET exceptúa del impuesto los **servicios de conexión y acceso a internet de los usuarios residenciales del estrato 3**.

**Dos condiciones:** que sea **usuario residencial** y que sea **estrato 3**. No cubre estratos 4, 5 o 6, ni usuarios comerciales.

**Un caso vecino del mismo artículo.** El numeral 8 excluye, en el **servicio telefónico local**, los **primeros 325 minutos mensuales** facturados a usuarios de **estratos 1, 2 y 3**, y el servicio telefónico prestado desde **teléfonos públicos**. Fíjese en que aquí la exclusión es parcial: solo los primeros 325 minutos.

**Efecto.** Al ser servicios excluidos, el IVA de las compras asociadas no es descontable; si el prestador tiene operaciones gravadas y excluidas, aplica la imputación proporcional del art. 490.

**Ojo con la numeración:** el art. 476 se ha renumerado por reformas. Verifique el numeral vigente antes de facturar.""",
"ET-476", 2026, art="ET arts. 476 y 490")

add("Vendo por internet a clientes del exterior y el servicio se usa allá. ¿Puedo pedir devolución del IVA?",
"""**Sí, si encaja en el literal c) del art. 481 del ET.**

Ese literal incluye entre los exentos **con derecho a devolución bimestral** los **servicios que sean prestados en el país y se utilicen exclusivamente en el exterior** por empresas o personas **sin negocios o actividades en Colombia**, de acuerdo con los requisitos que señale el reglamento.

**Condiciones:**
1. el servicio se presta en Colombia;
2. se utiliza **exclusivamente** en el exterior;
3. el destinatario **no tiene negocios ni actividades** en Colombia;
4. se cumplan los requisitos del reglamento.

**Obligación de soporte.** El mismo literal exige que quienes exporten servicios **conserven los documentos que acrediten debidamente la existencia de la operación**. Sin esa prueba, la devolución se cae.

**Ojo:** el art. 481 es taxativo ("únicamente"). Si el servicio no está en su lista, puede ser exento del art. 477 pero no tener devolución bimestral.

**Y revise el art. 489**, que regula el descuento y la devolución bimestral en estas operaciones.""",
"ET-481", 2026, art="ET arts. 481 y 489")
