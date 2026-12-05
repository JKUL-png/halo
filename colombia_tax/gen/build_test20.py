#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera los 20 ejemplos de prueba (lote piloto) para train_raw.jsonl."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # movido a gen/: la raiz es la carpeta de arriba
F = os.path.join(ROOT, "fuentes", "articulos_publicable.jsonl")
rows = {r["id"]: r for r in (json.loads(l) for l in open(F, encoding="utf-8") if l.strip())}

META = {"generator_model": "deepseek-v4.1-flash-fast", "provider": "refuseless", "date": "2026-12-02"}
NOTA = "Para su caso concreto, consulte a un contador."

def ex(q, a, rid, year, art=None):
    r = rows[rid]
    return {
        "messages": [{"role": "user", "content": q.strip()},
                     {"role": "assistant", "content": a.strip()}],
        "source_article": art or f"ET art. {r['articulo']}",
        "source_url": r["url"],
        "year": year,
        "meta": dict(META),
    }

E = []

# ---------------------------------------------------------------- IVA (9)
E.append(ex(
"Tengo una tienda de ropa en Medellín y además arreglo prendas. ¿Cuáles de esas dos actividades quedan gravadas con IVA?",
"""Le explico con lo que dice el Estatuto Tributario (ET) vigente para 2026.

**Qué grava el IVA.** El art. 420 del ET señala que el impuesto sobre las ventas se aplica, entre otros, a:
- la venta de bienes corporales muebles e inmuebles, con excepción de los expresamente excluidos (literal a);
- la prestación de servicios en el territorio nacional, con excepción de los expresamente excluidos (literal c).

**Sus dos actividades.**
1. **Venta de ropa.** Es venta de bienes corporales muebles, así que en principio está gravada. La única salida es que el bien concreto figure en las listas de excluidos (art. 424 del ET) o de exentos (art. 477 del ET). Si no está en esas listas, se aplica la tarifa general del 19% del art. 468 del ET para el año 2026.
2. **Arreglo de prendas.** Es un servicio prestado en Colombia. Para saber si paga IVA hay que revisar la lista de servicios exceptuados del art. 476 del ET; si el arreglo de prendas no aparece allí, es un servicio gravado.

**Cómo verificarlo.** El art. 420 no trae listas: remite a los artículos 424, 476 y 477. Por eso la respuesta no se puede dar solo con el 420; hay que buscar la actividad concreta en esas listas.

Si va a facturar, recuerde que el art. 511 del ET obliga a entregar factura o documento equivalente por todas las operaciones.

Para su caso concreto, consulte a un contador.""",
"ET-420", 2026))

E.append(ex(
"Le facturé a un cliente una venta el 20 de noviembre de 2026 y me va a pagar a 30 días. ¿En qué momento se causa el IVA?",
"""En la **fecha de la factura**, no en la fecha del pago.

El art. 429 del ET fija el momento de causación según el tipo de operación:

- **Ventas (literal a):** el impuesto se causa en la fecha de emisión de la factura o documento equivalente y, a falta de estos, en el momento de la entrega. Da igual que se haya pactado reserva de dominio, pacto de retroventa o condición resolutoria. Su caso del 20 de noviembre de 2026 entra aquí: el IVA se causó ese día, aunque el dinero llegue en diciembre.
- **Prestación de servicios (literal c):** se causa en la fecha de la factura o documento equivalente, o en la fecha de terminación del servicio o del pago o abono en cuenta, **la que fuere anterior**. Aquí sí influye el pago, porque puede adelantar la causación.
- **Importaciones (literal d):** al momento de la nacionalización del bien, y se liquida y paga junto con los derechos de aduana.

**Un detalle del parágrafo:** si después de la venta el valor convenido sube, se genera impuesto sobre ese mayor valor, en la fecha en que se cause.

Para su caso concreto, consulte a un contador.""",
"ET-429", 2026))

E.append(ex(
"¿Cuál es la tarifa general del IVA en 2026 y cuánto IVA pago por una venta de $2.500.000?",
"""**Tarifa general en 2026: 19%.**

El art. 468 del ET dispone que la tarifa general del impuesto sobre las ventas es del diecinueve por ciento (19%), salvo las excepciones contempladas en ese mismo título del Estatuto. Es decir, el 19% es la regla y las tarifas del 5% (arts. 468-1 y 468-3) o los bienes exentos y excluidos son la excepción.

**Cálculo de su venta.**

Fórmula: `IVA = base gravable × tarifa`

1. Base gravable: $2.500.000
2. Tarifa aplicable en 2026: 19% = 0,19
3. IVA = $2.500.000 × 0,19 = **$475.000**
4. Valor total a pagar por el cliente = $2.500.000 + $475.000 = **$2.975.000**

Ese cálculo supone que la base gravable es el valor total de la operación, como lo ordena el art. 447 del ET, y que no hay descuentos efectivos ni bienes excluidos.

Para su caso concreto, consulte a un contador.""",
"ET-468", 2026))

E.append(ex(
"Vendí una máquina por $10.000.000 y le cobré aparte $300.000 de flete y $150.000 de seguro. ¿Sobre qué valor liquido el IVA?",
"""Sobre **$10.450.000**, no sobre los $10.000.000.

El art. 447 del ET dice que en la venta y prestación de servicios la base gravable es el **valor total de la operación**, sea de contado o a crédito, e incluye entre otros los gastos directos de financiación (ordinaria, extraordinaria o moratoria), accesorios, acarreos, instalaciones, **seguros**, **comisiones**, garantías y demás erogaciones complementarias. Y aclara algo clave: se incluyen **aunque se facturen o convengan por separado** y aunque, mirados solos, no estén sometidos al impuesto.

El art. 448 del ET agrega que también integran la base los gastos hechos por cuenta o a nombre del comprador y el valor de los bienes que se entregan con motivo del servicio gravado.

**Cálculo.**

1. Valor del bien: $10.000.000
2. Flete: $300.000
3. Seguro: $150.000
4. Base gravable = $10.000.000 + $300.000 + $150.000 = **$10.450.000**
5. IVA al 19% (tarifa general del art. 468 para 2026) = $10.450.000 × 0,19 = **$1.985.500**
6. Total factura = $10.450.000 + $1.985.500 = **$12.435.500**

**Única excepción del 447:** si usted financia al cliente el pago del impuesto, los intereses de esa financiación del IVA no forman parte de la base (parágrafo).

Para su caso concreto, consulte a un contador.""",
"ET-447", 2026))

E.append(ex(
"¿El descuento que le doy a un cliente reduce la base del IVA?",
"""**Depende del tipo de descuento.** No todos restan.

El art. 454 del ET dice que **no** forman parte de la base gravable los descuentos efectivos que consten en la factura o documento equivalente, pero solo si se cumplen tres condiciones a la vez:

1. que sean **efectivos**;
2. que **consten en la factura** o documento equivalente;
3. que **no estén sujetos a ninguna condición** y resulten normales según la costumbre comercial.

El mismo artículo saca de la base el valor de los empaques y envases cuando, por convenio o costumbre, deban devolverse.

**Comparación numérica** (tarifa general del 19% del art. 468, vigente en 2026):

- **Descuento incondicional** de $100.000 sobre una factura de $1.000.000: base = $900.000; IVA = $900.000 × 0,19 = **$171.000**.
- **Descuento condicionado** (por ejemplo, por pronto pago): está sujeto a una condición —pagar dentro de cierto plazo—, así que no cumple el requisito de "no estar sujeto a ninguna condición". Bajo la lectura literal del art. 454 no aplica la exclusión y la base sigue siendo $1.000.000; IVA = **$190.000**.

La diferencia son $19.000 en el ejemplo. Por eso, antes de restar un descuento de la base, revise si es incondicional y si quedó escrito en la factura. Y ojo: el segundo caso es una interpretación del requisito legal, no una frase textual del artículo; conviene confirmarlo con su contador.

Para su caso concreto, consulte a un contador.""",
"ET-454", 2026))

E.append(ex(
"¿Qué tarifa de IVA tiene un plan de medicina prepagada y cuánto sería sobre una cuota mensual de $1.200.000?",
"""**Tarifa: 5%.** No es el 19% general.

El art. 468-3 del ET gravó con la tarifa del cinco por ciento (5%) una lista de servicios, y en el numeral 3 incluyó los planes de medicina prepagada y complementarios, las pólizas de seguros de cirugía y hospitalización, las pólizas de seguros de servicios de salud y, en general, los planes adicionales. Ese tratamiento rige desde el 1 de enero de 2013 y se mantiene en el texto vigente para 2026.

**Cálculo.**

Fórmula: `IVA = valor de la cuota × 5%`

1. Cuota mensual: $1.200.000
2. Tarifa: 5% = 0,05
3. IVA = $1.200.000 × 0,05 = **$60.000**
4. Valor total de la cuota = $1.200.000 + $60.000 = **$1.260.000**
5. En un año de 12 cuotas: IVA total = $60.000 × 12 = **$720.000**

**No confundir con excluido.** Una consulta médica o un servicio hospitalario para la salud humana está **excluido** del IVA por el numeral 1 del art. 476 del ET, o sea, no lleva impuesto. El plan de medicina prepagada, en cambio, es un servicio **gravado al 5%** por el art. 468-3. Son figuras distintas: excluido no es lo mismo que tarifa reducida.

Para su caso concreto, consulte a un contador.""",
"ET-468-3", 2026))

E.append(ex(
"Voy a vender mi carro particular, que usé para mí, y una moto que tenía en el negocio. ¿Esas ventas llevan IVA?",
"""**Depende de cómo se haga la venta.**

El parágrafo 1 del art. 420 del ET dice que el impuesto **no** se aplica a las ventas de activos fijos, **salvo** que se trate de las excepciones previstas para:

- bienes inmuebles de uso residencial,
- **automotores** y demás activos fijos que se vendan habitualmente a nombre y por cuenta de terceros,
- aerodinos.

**Cómo se lee en la práctica.**

1. **Venta ocasional de su activo fijo** (el carro que usó para usted, la moto del negocio): en principio no lleva IVA, porque el parágrafo 1 los saca del impuesto.
2. **Venta de automotores a nombre y por cuenta de terceros, como actividad habitual** (el caso típico del concesionario o del intermediario que consigna vehículos): cae en la excepción y sí se grava.

**Una precisión honesta:** el texto del parágrafo no es del todo claro sobre si la condición "que se vendan habitualmente a nombre y por cuenta de terceros" cubre solo a "los demás activos fijos" o también a los automotores. La lectura más extendida es que sí cubre a los automotores, pero es una interpretación del texto, no una frase literal del artículo.

**Ojo con la retención, que es otro tema.** El art. 398 del ET establece que los ingresos de personas naturales por enajenación de activos fijos están sometidos a retención en la fuente del **1%** del valor de la enajenación, y que se cancela previamente: ante notario si es bien raíz, ante las oficinas de tránsito si es vehículo automotor.

Es decir: puede que la venta no cause IVA y aun así tenga retención del 1%.

Para su caso concreto, consulte a un contador.""",
"ET-420", 2026))

E.append(ex(
"Un cliente me compra un servicio gravado por $4.000.000 y él es agente retenedor de IVA. ¿Cuánto me retiene y cuánto me consigna?",
"""Le retienen **$114.000** y le consignan **$4.646.000**, suponiendo que no hay una tarifa especial fijada por decreto para ese servicio.

El art. 437-1 del ET regula la retención en la fuente del IVA:

- se practica en el momento del pago o abono en cuenta, **lo que ocurra primero**;
- la retención puede ser **hasta del 50%** del valor del impuesto, según lo que determine el Gobierno nacional;
- en los pagos donde **no exista una retención especial establecida por decreto reglamentario, se aplica la tarifa del 15%**.

**Cálculo.**

1. Valor del servicio: $4.000.000
2. IVA al 19% (art. 468, tarifa general vigente en 2026): $4.000.000 × 0,19 = **$760.000**
3. Retención de IVA al 15% (art. 437-1): $760.000 × 0,15 = **$114.000**
4. Total factura: $4.000.000 + $760.000 = $4.760.000
5. Neto que le consignan: $4.760.000 − $114.000 = **$4.646.000**

**Dos casos donde la retención es del 100% del IVA** (parágrafos 1 y 2 del art. 437-1): los servicios gravados de los numerales 3 y 8 del art. 437-2, y los bienes de los arts. 437-4 y 437-5.

La retención no es un impuesto adicional: el art. 484-1 del ET permite llevar el IVA que le retuvieron como **menor valor del saldo a pagar o mayor valor del saldo a favor**, en la declaración del período en que se practicó la retención o en cualquiera de los dos períodos inmediatamente siguientes.

Para su caso concreto, consulte a un contador.""",
"ET-437-1", 2026))

E.append(ex(
"¿Qué porcentaje de retención de IVA me aplican si le vendo un computador a una entidad del Estado?",
"""El artículo **no fija ese porcentaje**. Lo que hace es poner el techo y la tarifa por defecto.

El art. 437-1 del ET establece tres cosas:

1. la retención **puede ser hasta del 50%** del valor del impuesto, de acuerdo con lo que determine el Gobierno nacional;
2. en los pagos en los que **no exista una retención especial establecida mediante decreto reglamentario**, se aplica el **15%**;
3. el Gobierno puede disminuir la tarifa para responsables que en los últimos seis períodos consecutivos hayan arrojado saldos a favor.

**Qué significa para su venta.** El art. 437-1 no trae una tabla de tarifas por tipo de bien. La tarifa concreta para la venta de un computador a una entidad pública está en un **decreto reglamentario** que no forma parte de este artículo, así que con el texto del Estatuto no se puede afirmar un porcentaje específico. Lo único que se puede decir con certeza es:

- el máximo legal es el 50% del IVA;
- si no hay tarifa especial aplicable, se usa el 15%.

**Además**, que la entidad estatal sea agente retenedor de IVA sí está en el Estatuto: el numeral 1 del art. 437-2 del ET incluye a la Nación, departamentos, distritos, municipios, establecimientos públicos y demás entidades del Estado.

Para su caso concreto, consulte a un contador.""",
"ET-437-1", 2026))

# ---------------------------------------------------------- Retención (6)
E.append(ex(
"Soy persona natural y tengo un almacén de materiales de construcción. ¿Estoy obligado a practicar retención en la fuente?",
"""**Puede que sí.** Depende de sus ingresos o de su patrimonio del año anterior.

**La regla general.** El art. 368 del ET define como agentes de retención, entre otros, a las entidades de derecho público, los fondos de inversión y de valores, los fondos de pensiones, los consorcios, las comunidades organizadas, las uniones temporales y las demás **personas naturales o jurídicas**, sucesiones ilíquidas y sociedades de hecho, que por sus funciones intervengan en actos u operaciones en los cuales deban, por expresa disposición legal, practicar la retención.

**La regla específica para personas naturales.** El art. 368-2 del ET precisa que las personas naturales **comerciantes** que en el año inmediatamente anterior tuvieran un **patrimonio bruto o unos ingresos brutos superiores a 30.000 UVT** también deben practicar retención en la fuente, sobre los pagos o abonos en cuenta por los conceptos de los arts. 392, 395 y 401 del ET.

**Cuánto son 30.000 UVT en pesos.** Con la UVT de 2026, fijada en $52.374 por la Resolución DIAN 000238 de 2025:

`30.000 UVT × $52.374 = $1.571.220.000`

Aplicando la regla de aproximación del art. 868 del ET (resultado superior a $10.000: se aproxima al múltiplo de mil más cercano), el umbral queda en **$1.571.220.000** para 2026, que ya es múltiplo de mil.

**Ojo con el "o".** La norma dice patrimonio bruto **o** ingresos brutos. Basta con superar uno de los dos para quedar obligado, y se mira el año inmediatamente anterior.

Para su caso concreto, consulte a un contador.""",
"ET-368-2", 2026,
art="ET arts. 368 y 368-2"))

E.append(ex(
"¿En qué casos no se practica retención en la fuente?",
"""El art. 369 del ET enumera los pagos que **no** están sujetos a retención:

1. **Pagos o abonos en cuenta a:**
   - los no contribuyentes no declarantes del art. 22 del ET (literal a);
   - las entidades no contribuyentes declarantes del art. 23 del ET (literal b);
   - las entidades intervenidas por la Superintendencia de Servicios Públicos Domiciliarios (literal c). En este caso tampoco hay lugar a autorretención por renta.
2. **Pagos exentos por disposición especial** en cabeza de quien los recibe.
3. **Pagos que ya están sujetos a retención por otros conceptos** en virtud de disposiciones especiales.

Y el parágrafo agrega una regla puntual: las transacciones realizadas a través de la **Bolsa de Energía** en ningún caso están sometidas a retención en la fuente.

**Cómo usarlo.** Antes de retener, revise en este orden: ¿el beneficiario es una de las entidades del numeral 1? ¿el pago es exento en cabeza de él? ¿ya hay retención por otro concepto sobre ese mismo pago? Si alguna respuesta es sí, no se retiene. Si ninguna aplica, se retiene según el concepto (arts. 392, 401, 408 y siguientes del ET).

Tenga en cuenta que el art. 418 del ET agrega otro supuesto de no retención: los pagos que no correspondan a rentas o ganancias ocasionales de fuente nacional, lo que hay que poder demostrar cuando la DIAN lo exija.

Para su caso concreto, consulte a un contador.""",
"ET-369", 2026))

E.append(ex(
"Le pagué $3.000.000 de honorarios a un contador que no está obligado a declarar renta. ¿Cuánto le retengo?",
"""Le retiene **$300.000** y le gira **$2.700.000**.

El art. 392 del ET fija la tarifa para honorarios y comisiones cuando quien los recibe es un contribuyente **no obligado a presentar declaración de renta**: el **10%** del valor del pago o abono en cuenta. La misma tarifa del 10% aplica a los pagos de contratos de consultoría y a los honorarios en contratos de administración delegada.

**Cálculo.**

Fórmula: `retención = valor del pago × 10%`

1. Honorarios: $3.000.000
2. Tarifa aplicable en 2026: 10% = 0,10
3. Retención = $3.000.000 × 0,10 = **$300.000**
4. Neto a girar = $3.000.000 − $300.000 = **$2.700.000**

**Un dato importante del mismo artículo.** Si el contador **sí** estuviera obligado a declarar, esa tarifa del 10% no aplica: el art. 392 remite a la tarifa que señale el **Gobierno Nacional**. Es decir, para obligados a declarar el Estatuto no trae el porcentaje en su texto.

**Límite general.** El inciso 2 del art. 392 dispone que, para honorarios, comisiones y arrendamientos, los porcentajes que fije el Gobierno no pueden superar el 20% del pago; y para servicios no profesionales, el 15%.

Para su caso concreto, consulte a un contador.""",
"ET-392", 2026))

E.append(ex(
"Contraté a una persona natural no obligada a declarar para que me haga el mantenimiento de jardines, por $5.000.000. ¿Qué retención le practico?",
"""Le retiene **$300.000**, es decir, el **6%**.

El art. 392 del ET, en el inciso sobre servicios, establece que la tarifa de retención para los **servicios** percibidos por contribuyentes **no obligados a presentar declaración de renta** es del **seis por ciento (6%)** del valor del pago o abono en cuenta. Para los obligados a declarar, en cambio, la tarifa es la que señale el Gobierno Nacional.

**Cálculo.**

Fórmula: `retención = valor del servicio × 6%`

1. Valor del servicio: $5.000.000
2. Tarifa aplicable en 2026: 6% = 0,06
3. Retención = $5.000.000 × 0,06 = **$300.000**
4. Neto a girar = $5.000.000 − $300.000 = **$4.700.000**

**Dos precisiones del mismo art. 392:**

- el inciso 2 pone un techo: tratándose de **servicios no profesionales**, la tarifa no puede sobrepasar el **15%** del pago;
- si el servicio lo presta una **IPS** y es un servicio integral de salud que comprende hospitalización, radiología, medicamentos, exámenes y análisis de laboratorio, la tarifa es del **2%**.

El mantenimiento de jardines no es un servicio profesional ni un servicio de salud, así que se ubica en la regla del 6% para no obligados a declarar.

Para su caso concreto, consulte a un contador.""",
"ET-392", 2026))

E.append(ex(
"Voy a vender un apartamento por $180.000.000. ¿Me practican retención en la fuente y cuánto es?",
"""Sí. La retención es de **$1.800.000**, o sea el **1%**.

El art. 398 del ET dispone que los ingresos que obtengan las **personas naturales** por concepto de **enajenación de activos fijos** están sometidos a una retención en la fuente equivalente al **uno por ciento (1%)** del valor de la enajenación.

**Cálculo.**

Fórmula: `retención = valor de la enajenación × 1%`

1. Valor de venta: $180.000.000
2. Tarifa aplicable en 2026: 1% = 0,01
3. Retención = $180.000.000 × 0,01 = **$1.800.000**

**Cuándo y dónde se paga.** El mismo art. 398 dice que la retención debe cancelarse **previamente a la enajenación del bien**:
- ante el **notario**, si es bien raíz (su caso del apartamento);
- ante las **oficinas de Tránsito**, si es vehículo automotor;
- ante las entidades autorizadas para recaudar impuestos, en los demás casos.

Es decir, no es una retención que se descuente después del pago: en inmuebles se paga antes de la escritura.

**No confundir con IVA.** Que haya retención del 1% no significa que la venta cause IVA. Para el IVA hay que mirar el parágrafo 1 del art. 420 del ET, que excluye las ventas de activos fijos con ciertas excepciones.

Para su caso concreto, consulte a un contador.""",
"ET-398", 2026))

E.append(ex(
"Le pagué $50.000.000 a una empresa de Estados Unidos sin domicilio en Colombia por una consultoría. ¿Qué retención debo hacer?",
"""Debe retener **$10.000.000**, el **20%**.

El art. 408 del ET, en su segundo inciso, establece que los pagos o abonos en cuenta por concepto de **consultorías, servicios técnicos y de asistencia técnica** prestados por personas **no residentes o no domiciliadas en Colombia** están sujetos a retención en la fuente a la **tarifa única del 20%**, a título de impuesto de renta, **bien sea que se presten en el país o desde el exterior**.

Y el art. 406 del ET confirma el deber de retener: deben hacerlo quienes paguen rentas sujetas a impuesto en Colombia a favor de sociedades u otras entidades extranjeras sin domicilio en el país (numeral 1).

**Cálculo.**

Fórmula: `retención = valor del pago × 20%`

1. Valor del pago: $50.000.000
2. Tarifa: 20% = 0,20
3. Retención = $50.000.000 × 0,20 = **$10.000.000**
4. Neto a girar al exterior = $50.000.000 − $10.000.000 = **$40.000.000**

**Ojo: no todas las tarifas del 408 son del 20%.** El mismo artículo tiene tarifas distintas según el concepto, por ejemplo:

- intereses o rendimientos financieros a no residentes, en créditos de un año o más, y el componente financiero del leasing: **15%**;
- leasing de naves, helicópteros y aerodinos: **1%**;
- prima cedida por reaseguros: **1%**;
- administración o dirección del art. 124 del ET: **33%**;
- venta de bienes o servicios de no residentes con presencia económica significativa: **10%**.

Para su caso concreto, consulte a un contador.""",
"ET-408", 2026,
art="ET arts. 406 y 408"))

# ------------------------------------------------------------ Renta PN (3)
E.append(ex(
"¿Hasta qué monto están exentas las cesantías en el impuesto de renta de 2026?",
"""Depende del salario promedio de los últimos seis meses. El tope es de **350 UVT** de ingreso mensual promedio.

El numeral 4 del art. 206 del ET declara exentos el **auxilio de cesantía y los intereses sobre cesantías**, siempre que quien los recibe tenga un ingreso mensual promedio, en los seis últimos meses de la relación laboral, que **no exceda de 350 UVT**.

**Cuánto son 350 UVT en 2026.** Con la UVT de 2026 en $52.374 (Resolución DIAN 000238 de 2025):

`350 UVT × $52.374 = $18.330.900`

Aplicando la regla del art. 868 del ET (más de $10.000: se aproxima al múltiplo de mil más cercano): **$18.331.000** de ingreso mensual promedio.

**Si el promedio supera las 350 UVT**, la cesantía no queda exenta por completo. El mismo numeral 4 trae una tabla de parte no gravada:

| Salario mensual promedio | Parte no gravada |
|---|---|
| Entre 350 y 410 UVT | 90% |
| Entre 410 y 470 UVT | 80% |
| Entre 470 y 530 UVT | 60% |
| Entre 530 y 590 UVT | 40% |
| Entre 590 y 650 UVT | 20% |
| De 650 UVT en adelante | 0% |

**Ejemplo con el tope.** Si el ingreso mensual promedio fue de $18.000.000 en 2026, está por debajo de $18.331.000, así que la cesantía y sus intereses quedan exentos.

Ojo: este beneficio del numeral 4 es distinto de la renta exenta del 25% del numeral 10 del art. 206, que tiene su propio límite de 790 UVT anuales.

Para su caso concreto, consulte a un contador.""",
"ET-206", 2026))

E.append(ex(
"¿Cuánto puedo restar por rentas exentas y deducciones en la cédula general? Tengo ingresos de $200.000.000 y ninguna renta no constitutiva.",
"""Puede restar **$70.181.000**, no el 40% completo, porque se topa con el límite en UVT.

El numeral 3 del art. 336 del ET permite restar de la cédula general todas las **rentas exentas y deducciones especiales** imputables a esa cédula, con dos límites que operan juntos:

1. no pueden exceder el **40%** del resultado del numeral anterior (los ingresos menos los ingresos no constitutivos de renta);
2. y en todo caso no pueden exceder **1.340 UVT anuales**.

**Paso 1: el 40%.**

`$200.000.000 × 40% = $80.000.000`

**Paso 2: el tope en UVT.** Con la UVT de 2026 en $52.374:

`1.340 UVT × $52.374 = $70.181.160`

Aproximando al múltiplo de mil más cercano (art. 868 del ET): **$70.181.000**.

**Paso 3: se toma el menor.** Entre $80.000.000 y $70.181.000, el límite es **$70.181.000**. Ese es el máximo que puede restar.

**Resultado.** Renta líquida gravable de la cédula general = $200.000.000 − $70.181.000 = **$129.819.000**.

**Adicional por dependientes.** El mismo numeral 3 permite deducir **72 UVT por dependiente, hasta 4 dependientes**, por encima del límite anterior. En 2026: 72 UVT × $52.374 = $3.770.928, que aproximado da **$3.771.000** por dependiente; con 4 dependientes, 288 UVT = **$15.084.000**.

La tarifa que se aplica a esa renta líquida está en el art. 241 del ET.

Para su caso concreto, consulte a un contador.""",
"ET-336", 2026))

E.append(ex(
"Tengo ingresos de $70.000.000 al año y un patrimonio de $230.000.000. No soy responsable de IVA. ¿Estoy obligado a declarar renta en 2026?",
"""Con esas cifras, **no** estaría obligado, siempre que sean los valores del año gravable y no supere ninguno de los dos topes.

El numeral 1 del art. 592 del ET dice que no están obligados a presentar declaración de renta los contribuyentes **personas naturales** y sucesiones ilíquidas que:

- **no** sean responsables del impuesto a las ventas;
- hayan obtenido en el año o período gravable **ingresos brutos inferiores a 1.400 UVT**;
- y tengan un **patrimonio bruto** al último día del año que **no exceda de 4.500 UVT**.

**Los topes en pesos para 2026.** Con la UVT de 2026 en $52.374:

- Ingresos: `1.400 UVT × $52.374 = $73.323.600` → aproximado, **$73.324.000**
- Patrimonio: `4.500 UVT × $52.374 = $235.683.000` → **$235.683.000** (ya es múltiplo de mil)

**Comparación.**

| Concepto | Su valor | Tope 2026 | ¿Cumple? |
|---|---|---|---|
| Ingresos brutos | $70.000.000 | $73.324.000 | Sí |
| Patrimonio bruto | $230.000.000 | $235.683.000 | Sí |
| Responsable de IVA | No | Debe ser no responsable | Sí |

Como cumple las tres condiciones, no estaría obligado a declarar.

**Dos advertencias.** Primero, los topes se comparan con los valores del año gravable, así que si sus ingresos o su patrimonio suben, cambia la conclusión. Segundo, los **asalariados** tienen una regla adicional en el art. 593 del ET: que al menos el 80% de sus ingresos brutos venga de una relación laboral, además de otros requisitos.

Para su caso concreto, consulte a un contador.""",
"ET-592", 2026))

# ----------------------------------------------------------------- UVT (2)
E.append(ex(
"¿Qué es la UVT y cuánto vale en 2026? ¿Cómo paso 500 UVT a pesos?",
"""La UVT es la **Unidad de Valor Tributario**: una medida de valor que sirve para expresar y actualizar las cifras de las normas tributarias.

**Qué dice el art. 868 del ET.**

- Crea la UVT para unificar y facilitar el cumplimiento de las obligaciones tributarias y como medida para ajustar los valores de las normas de impuestos administrados por la DIAN.
- Su valor se **reajusta cada año** con la variación del índice de precios al consumidor para ingresos medios que certifique el DANE, entre el 1 de octubre del año anterior al gravable y la misma fecha del año anterior a este.
- El Director General de la DIAN debe publicar el valor mediante **resolución antes del 1 de enero** de cada año. Si no lo publica a tiempo, el contribuyente aplica el aumento autorizado.
- Todas las cifras y valores absolutos de las normas tributarias se expresan en UVT.

**Valor en 2026: $52.374.** Lo fijó la Resolución DIAN 000238 de 2025, que en su artículo 1 dispone que la UVT que regirá durante el año 2026 es de cincuenta y dos mil trescientos setenta y cuatro pesos.

**Conversión de 500 UVT a pesos.**

Fórmula: `valor en pesos = número de UVT × valor de la UVT del año`

1. UVT 2026: $52.374
2. 500 UVT × $52.374 = **$26.187.000**

Ese resultado ya es múltiplo de mil, así que no requiere ajuste por la regla de aproximación del art. 868.

**Para comparar:** la UVT fue de $47.065 en 2024 (Resolución DIAN 000187 de 2023) y de $49.799 en 2025 (Resolución DIAN 000193 de 2024). Por eso ninguna cifra en UVT se puede convertir a pesos sin decir de qué año es la UVT.

Para su caso concreto, consulte a un contador.""",
"UVT-2026", 2026,
art="ET art. 868 y Resolución DIAN 000238 de 2025, art. 1"))

E.append(ex(
"El artículo 868 habla de aproximar las cifras en UVT cuando se pasan a pesos. ¿Cómo funciona exactamente?",
"""El art. 868 del ET fija tres reglas de aproximación, según el tamaño del resultado:

| Si el resultado es... | Se aproxima a... |
|---|---|
| $100 o menos | el número entero más próximo (se prescinde de las fracciones de peso) |
| entre $100 y $10.000 | el múltiplo de **100** más cercano |
| más de $10.000 | el múltiplo de **1.000** más cercano |

La lógica es obtener cifras enteras y de fácil operación.

**Ejemplos con la UVT de 2026 ($52.374).** Multiplico primero y después aplico la regla que corresponda **al resultado**, no a la cifra en UVT:

1. **1 UVT:**
   `1 × $52.374 = $52.374` → pasa de $10.000 → múltiplo de 1.000 más cercano → **$52.000**

   Ojo con este: aunque 1 UVT suena a una cifra pequeña, lo que cuenta es el resultado **en pesos**, y $52.374 ya supera los $10.000. Por eso se redondea al mil, no al ciento.

2. **3 UVT** (la base mensual del bingo por cada silla, art. 420 del ET):
   `3 × $52.374 = $157.122` → pasa de $10.000 → múltiplo de 1.000 más cercano → **$157.000**

3. **10 UVT** (base de máquinas tragamonedas en locales cuya actividad principal es otra, art. 420):
   `10 × $52.374 = $523.740` → pasa de $10.000 → **$524.000**

4. **290 UVT** (base de las mesas de juego, art. 420):
   `290 × $52.374 = $15.188.460` → **$15.188.000**

5. **1.340 UVT** (tope de rentas exentas y deducciones, art. 336):
   `1.340 × $52.374 = $70.181.160` → **$70.181.000**

Ojo con el orden de las reglas: el tramo se escoge por el valor **en pesos** ya multiplicado. Por eso 3 UVT, que suenan a una cifra pequeña, ya caen en la regla del múltiplo de mil. Y 1 UVT también: $52.374 es más de $10.000, así que va al múltiplo de mil ($52.000) y no al de cien.

**Por qué importa.** Si usted convierte una cifra en UVT y no aplica la regla, puede terminar usando un tope distinto al que la norma permite. Y como el valor de la UVT cambia cada año, la conversión siempre debe hacerse con la UVT del año correspondiente: $47.065 en 2024, $49.799 en 2025 y $52.374 en 2026.

Para su caso concreto, consulte a un contador.""",
"ET-868", 2026))

# --------------------------------------------------------------- validación
assert len(E) == 20, len(E)
out = os.path.join(ROOT, "train_raw.jsonl")
with open(out, "w", encoding="utf-8") as f:
    for e in E:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")
print("escrito:", out, len(E), "ejemplos")
