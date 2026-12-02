# Skill de presupuestos para Claude

Convierte el mensaje de un cliente en un presupuesto en PDF, siempre con el mismo formato y con tu estilo.
Antes de calcular pregunta lo que falta, hace las cuentas con código y te entrega el PDF y un mensaje listo para WhatsApp.

**Guía paso a paso:** https://robcat.cl/aprende/skill-presupuestos · **Muestra:** [`muestra/presupuesto-pasteleria.pdf`](muestra/presupuesto-pasteleria.pdf)

## Qué hay aquí
- `presupuestos/SKILL.md`: las instrucciones para Claude. Arriba están **«Datos de mi negocio»** y **«Mi estilo»**, que llenas una vez.
- `presupuestos/plantilla.py`: dibuja el PDF. No hace cuentas ni se conecta a internet: solo lee un JSON y escribe un PDF.

## Cómo usarla
1. Descarga el ZIP desde la guía, o este repo (Code › Download ZIP), y llena tus datos en `presupuestos/SKILL.md`.
   Si quieres logo, copia tu PNG o JPG dentro de `presupuestos/` y escribe su nombre en «Mi estilo».
2. Comprime la carpeta `presupuestos` en un ZIP.
3. En Claude: Ajustes › activa «Ejecución de código». Luego Personalizar › Skills › sube el ZIP. Funciona en el plan gratuito.
4. Pega el mensaje de tu cliente y pídele un presupuesto. **Revisa siempre el total antes de enviarlo.**

## Licencia
MIT (ver `LICENSE`). Úsala, cámbiala y compártela.
