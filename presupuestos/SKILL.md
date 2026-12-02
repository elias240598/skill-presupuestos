---
name: presupuestos
description: Convierte notas sueltas de un pedido (mensajes, audios, apuntes) en un presupuesto ordenado, siempre con el mismo formato. Úsala al pedir un presupuesto o cotización.
---

# Presupuestos

Convierte lo que el usuario anotó de un pedido en un presupuesto listo para enviar al cliente, **siempre con el mismo formato**.

## Datos de mi negocio (rellénalos una vez)
Edita este bloque antes de subir la skill. Si sigue con corchetes, pide estos datos al empezar y, al final, recuérdale al
usuario que los escriba en este archivo y vuelva a subir la skill para no repetirlos.
- Nombre del negocio: [Tu negocio]
- Contacto: [teléfono · correo]
- Identificación fiscal (si corresponde): [RUT / NIF / RFC]
- Impuesto que se suma: [p. ej., IVA 19 %, o «no aplica»]
- Moneda: [CLP / MXN / EUR / USD…]
- Los precios que doy son: [netos (el impuesto se suma) / finales (ya incluyen el impuesto)]
- Datos para transferencia (opcional): [banco · cuenta · titular]
- Validez del presupuesto: [p. ej., 15 días]
- Condiciones de pago: [p. ej., 50 % al aceptar, 50 % al entregar]

## Mi estilo (opcional)
- Color de mi marca: [p. ej., #E8638B; si sigue con corchetes, usa #3B5BDB]
- Logo: [nombre del archivo PNG o JPG que pusiste en esta carpeta, p. ej. logo.png; o «sin logo»]
- Frase del pie: [p. ej., «Hecho a mano, con cariño. ¡Gracias por preferirnos!»]

## Pasos
1. **Lee las notas** y saca: cliente, qué pide, cantidades, precios que el usuario ya dio, fecha de entrega o del evento,
   detalles especiales (un texto, un color, una medida) y condiciones. Entiende la jerga de precios local («45 lucas» = 45.000
   pesos chilenos; «2 mil» = 2.000) y repite el número convertido en la pregunta del paso 2 si hay duda.
2. **Pregunta lo que falte antes de calcular**, en una sola lista corta: precios, cantidades o el nombre del cliente que
   falten y, si «Datos de mi negocio» no lo dice, **si los precios son netos o finales**, la **validez** y las
   **condiciones de pago** (por ejemplo, el anticipo). Si el usuario no las quiere, no las inventes y sigue sin ellas.
   El contacto del cliente es opcional.
   **Nunca inventes precios ni cantidades.**
3. **Calcula con código** (no de memoria): subtotal por línea = cantidad × precio unitario; suma; impuesto sobre la suma
   (si los precios son finales, se desglosa: neto = total ÷ (1 + tasa)); total; y el anticipo en dinero si las condiciones
   lo piden (el saldo es el total menos el anticipo, para que siempre cuadre). Redondea solo al final, según la moneda.
4. **Arma el presupuesto** con esta estructura, en este orden:
   1. Encabezado: datos de mi negocio, número de presupuesto (AAAA-MM-DD-01 si el usuario no lleva numeración) y fecha.
   2. Cliente: nombre y contacto.
   3. Tabla: descripción · cantidad · precio unitario · subtotal. Los detalles especiales van en una línea «Detalles» debajo.
   4. Subtotal, impuesto (con su porcentaje) y **total** destacado.
   5. Fecha de entrega, validez y condiciones de pago (con el anticipo en dinero y, si hay, los datos de transferencia).
      Si la validez vence antes de la entrega, avísalo al usuario: no lo cambies tú.
   6. Una línea final amable para aceptar («Para confirmar, responde este mensaje»).
5. **Dibuja el PDF con `plantilla.py`** (está en esta carpeta; no armes el diseño a mano): escribe un `datos.json` con los
   campos que explica el encabezado del script, con los montos ya calculados y formateados según la moneda, el color, el logo
   (ruta dentro de esta carpeta) y la frase de «Mi estilo», y corre `python plantilla.py datos.json Presupuesto_<cliente>_<número>.pdf`.
   Si el usuario pide Word, arma el documento con la misma estructura y su color.
6. **Entrega dos cosas:** el presupuesto como documento (PDF por defecto) y, debajo, un
   mensaje de 3–4 líneas listo para pegar en WhatsApp o en un correo, con el total (diciendo si incluye el impuesto), el
   anticipo y la validez.
7. **Revisa antes de entregar:** que los subtotales sumen el total, que el impuesto sea el de «Datos de mi negocio» y que no
   quede ningún campo entre corchetes.

## Tono
Claro y cordial, en el idioma de las notas. Sin letra chica ni descuentos que el usuario no pidió.
