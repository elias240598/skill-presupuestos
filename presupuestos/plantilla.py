"""Dibuja el presupuesto en PDF, siempre con el mismo diseño.

Uso:  python plantilla.py datos.json presupuesto.pdf

El JSON trae los datos ya calculados (este script no hace cuentas: solo dibuja). Campos:
  negocio: {nombre, contacto, fiscal?, logo?}   logo = ruta a un PNG o JPG (opcional)
  estilo: {color?, pie?}                         color en hexadecimal, p. ej. "#E8638B"
  numero, fecha
  cliente: {nombre, contacto?}
  items: [{descripcion, cantidad, precio, subtotal}]   montos como texto ya formateado
  detalles?                                      línea de detalles especiales
  subtotal, impuesto: {etiqueta, monto}?, total, nota_total?   p. ej. "IVA incluido"
  entrega?, validez?, condiciones?: [texto], transferencia?, cierre?
Requiere reportlab (viene instalado en el entorno de ejecución de código de Claude).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen.canvas import Canvas

ANCHO, ALTO = A4
MARGEN = 18 * mm
TINTA = colors.HexColor("#2B2B33")
GRIS = colors.HexColor("#6B6B76")


def _color(hexa: str | None) -> colors.Color:
    try:
        return colors.HexColor(hexa or "#3B5BDB")
    except ValueError:
        return colors.HexColor("#3B5BDB")


def _claro(c: colors.Color, cuanto: float) -> colors.Color:
    """Mezcla el color con blanco (cuanto = 0 → igual, 1 → blanco)."""
    return colors.Color(
        c.red + (1 - c.red) * cuanto,
        c.green + (1 - c.green) * cuanto,
        c.blue + (1 - c.blue) * cuanto,
    )


def _texto(
    cv: Canvas,
    x: float,
    y: float,
    txt: str,
    fuente: str,
    tam: float,
    color: colors.Color,
    ancho: float,
) -> float:
    """Escribe con salto de línea y devuelve la y siguiente."""
    cv.setFont(fuente, tam)
    cv.setFillColor(color)
    for linea in simpleSplit(str(txt), fuente, tam, ancho):
        cv.drawString(x, y, linea)
        y -= tam * 1.35
    return y


def dibujar(d: dict, salida: str) -> None:
    """Dibuja el presupuesto `d` en el PDF `salida`."""
    neg, est = d.get("negocio", {}), d.get("estilo", {})
    marca = _color(est.get("color"))
    cv = Canvas(salida, pagesize=A4)
    cv.setTitle(f"Presupuesto {d.get('numero', '')}")
    util = ANCHO - 2 * MARGEN

    # Franja superior con logo y nombre
    alto_franja = 38 * mm
    cv.setFillColor(marca)
    cv.rect(0, ALTO - alto_franja, ANCHO, alto_franja, stroke=0, fill=1)
    x_nombre = MARGEN
    logo = neg.get("logo")
    if logo and Path(logo).exists():
        img = ImageReader(logo)
        iw, ih = img.getSize()
        h = 24 * mm
        w = h * iw / ih
        cv.drawImage(img, MARGEN, ALTO - alto_franja + 7 * mm, w, h, mask="auto")
        x_nombre = MARGEN + w + 6 * mm
    cv.setFillColor(colors.white)
    cv.setFont("Helvetica-Bold", 22)
    cv.drawString(x_nombre, ALTO - 19 * mm, str(neg.get("nombre", "")))
    cv.setFont("Helvetica", 9.5)
    linea = " · ".join(str(v) for v in (neg.get("contacto"), neg.get("fiscal")) if v)
    cv.drawString(x_nombre, ALTO - 26 * mm, linea)

    # Etiqueta del número
    cv.setFont("Helvetica-Bold", 10)
    etiqueta = f"PRESUPUESTO N° {d.get('numero', '')}"
    ew = cv.stringWidth(etiqueta, "Helvetica-Bold", 10) + 10 * mm
    cv.setFillColor(colors.white)
    cv.roundRect(ANCHO - MARGEN - ew, ALTO - 22 * mm, ew, 9 * mm, 4.5 * mm, stroke=0, fill=1)
    cv.setFillColor(marca)
    cv.drawCentredString(ANCHO - MARGEN - ew / 2, ALTO - 19 * mm, etiqueta)
    cv.setFillColor(colors.white)
    cv.setFont("Helvetica", 9.5)
    cv.drawRightString(ANCHO - MARGEN, ALTO - 28 * mm, f"Fecha: {d.get('fecha', '')}")

    # Cliente
    y = ALTO - alto_franja - 12 * mm
    cli = d.get("cliente", {})
    cv.setFont("Helvetica-Bold", 8.5)
    cv.setFillColor(marca)
    cv.drawString(MARGEN, y, "PARA")
    y -= 6 * mm
    cv.setFont("Helvetica-Bold", 13)
    cv.setFillColor(TINTA)
    cv.drawString(MARGEN, y, str(cli.get("nombre", "")))
    if cli.get("contacto"):
        y -= 5 * mm
        cv.setFont("Helvetica", 9.5)
        cv.setFillColor(GRIS)
        cv.drawString(MARGEN, y, str(cli["contacto"]))
    y -= 10 * mm

    # Tabla
    cols = [util * 0.52, util * 0.12, util * 0.18, util * 0.18]
    xs = [MARGEN]
    for c in cols[:-1]:
        xs.append(xs[-1] + c)
    cv.setFillColor(marca)
    cv.roundRect(MARGEN, y - 3 * mm, util, 9 * mm, 2 * mm, stroke=0, fill=1)
    cv.setFillColor(colors.white)
    cv.setFont("Helvetica-Bold", 9.5)
    cab = ["Descripción", "Cant.", "Precio unit.", "Subtotal"]
    cv.drawString(xs[0] + 3 * mm, y, cab[0])
    for i in (1, 2, 3):
        cv.drawRightString(xs[i] + cols[i] - 3 * mm, y, cab[i])
    y -= 9 * mm
    for n, it in enumerate(d.get("items", [])):
        lineas = simpleSplit(str(it.get("descripcion", "")), "Helvetica", 10, cols[0] - 6 * mm)
        alto = max(1, len(lineas)) * 13.5 + 8
        if n % 2 == 0:
            cv.setFillColor(_claro(marca, 0.9))
            cv.rect(MARGEN, y - alto + 10.5, util, alto, stroke=0, fill=1)
        cv.setFillColor(TINTA)
        cv.setFont("Helvetica", 10)
        yy = y
        for ln in lineas:
            cv.drawString(xs[0] + 3 * mm, yy, ln)
            yy -= 13.5
        for i, k in ((1, "cantidad"), (2, "precio"), (3, "subtotal")):
            cv.drawRightString(xs[i] + cols[i] - 3 * mm, y, str(it.get(k, "")))
        y -= alto
    if d.get("detalles"):
        y -= 2 * mm
        y = _texto(
            cv,
            MARGEN + 3 * mm,
            y,
            f"Detalles: {d['detalles']}",
            "Helvetica-Oblique",
            9.5,
            GRIS,
            util - 6 * mm,
        )

    # Totales
    y -= 6 * mm
    xr = ANCHO - MARGEN
    xl = ANCHO - MARGEN - 75 * mm
    cv.setFont("Helvetica", 10)
    cv.setFillColor(GRIS)
    filas = [("Subtotal", d.get("subtotal"))]
    imp = d.get("impuesto")
    if imp:
        filas.append((imp.get("etiqueta", "Impuesto"), imp.get("monto")))
    for et, monto in filas:
        if monto is None:
            continue
        cv.drawString(xl, y, str(et))
        cv.drawRightString(xr, y, str(monto))
        y -= 6 * mm
    y -= 5 * mm
    cv.setFillColor(marca)
    cv.roundRect(xl - 4 * mm, y - 8 * mm, 79 * mm, 14 * mm, 3 * mm, stroke=0, fill=1)
    cv.setFillColor(colors.white)
    cv.setFont("Helvetica-Bold", 12)
    cv.drawString(xl, y - 2.5 * mm, "TOTAL")
    cv.setFont("Helvetica-Bold", 16)
    cv.drawRightString(xr - 1 * mm, y - 3 * mm, str(d.get("total", "")))
    y -= 13 * mm
    if d.get("nota_total"):
        cv.setFont("Helvetica", 8.5)
        cv.setFillColor(GRIS)
        cv.drawRightString(xr, y, str(d["nota_total"]))
    y -= 12 * mm

    # Entrega y condiciones en dos columnas
    mitad = util / 2 - 4 * mm
    izq = [("ENTREGA", d.get("entrega")), ("VALIDEZ", d.get("validez"))]
    der = [
        ("CONDICIONES DE PAGO", "\n".join(d.get("condiciones") or [])),
        ("TRANSFERENCIA", d.get("transferencia")),
    ]
    y_fin = y
    for x, bloque in ((MARGEN, izq), (MARGEN + util / 2 + 4 * mm, der)):
        yy = y
        for titulo, valor in bloque:
            if not valor:
                continue
            cv.setFont("Helvetica-Bold", 8.5)
            cv.setFillColor(marca)
            cv.drawString(x, yy, titulo)
            yy -= 5 * mm
            for parte in str(valor).split("\n"):
                yy = _texto(cv, x, yy, parte, "Helvetica", 10, TINTA, mitad)
            yy -= 4 * mm
        y_fin = min(y_fin, yy)
    y = y_fin - 4 * mm
    if d.get("cierre"):
        _texto(cv, MARGEN, y, d["cierre"], "Helvetica-Bold", 10.5, TINTA, util)

    # Pie
    cv.setFillColor(_claro(marca, 0.85))
    cv.rect(0, 0, ANCHO, 16 * mm, stroke=0, fill=1)
    cv.setFillColor(marca)
    cv.setFont("Helvetica-Bold", 10)
    cv.drawCentredString(ANCHO / 2, 9 * mm, str(est.get("pie") or "¡Gracias por preferirnos!"))
    cv.setFont("Helvetica", 8)
    cv.setFillColor(GRIS)
    cv.drawCentredString(ANCHO / 2, 4.5 * mm, linea)
    cv.showPage()
    cv.save()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python plantilla.py datos.json presupuesto.pdf")
    dibujar(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2])
    print(f"PDF listo: {sys.argv[2]}")
