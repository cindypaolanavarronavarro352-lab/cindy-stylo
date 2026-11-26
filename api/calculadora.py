import html
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs


# Servicios y precios originales de Cindy Stylo
PRECIOS = {
    "1": ("Semipermanente", 35000),
    "2": ("Polygel", 60000),
    "3": ("Soft Gel", 55000),
    "4": ("Tradicional", 25000),
    "5": ("Manicure y Pedicure", 40000),
    "6": ("Trenzas para Niñas", 25000),
    "7": ("Decoración / Piedras", 10000),
    "8": ("Diseño Personalizado", 15000)
}


def formato_pesos(valor):
    """Convierte un número al formato de pesos colombianos."""
    return f"${valor:,.0f}".replace(",", ".")


def calcular_servicios(seleccionados):
    """Calcula el total de los servicios seleccionados."""

    servicios_elegidos = []
    total = 0

    for numero in seleccionados:
        if numero not in PRECIOS:
            raise ValueError("Se recibió una opción de servicio no válida.")

        nombre, precio = PRECIOS[numero]

        servicios_elegidos.append({
            "nombre": nombre,
            "precio": precio
        })

        total += precio

    if not servicios_elegidos:
        raise ValueError("Debes seleccionar al menos un servicio.")

    return servicios_elegidos, total


def crear_pagina(titulo, contenido):
    """Construye la página HTML que muestra el resultado."""

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(titulo)} | Cindy Stylo</title>

    <style>
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #f9e8ed, #fffaf6);
            color: #49353c;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 25px;
        }}

        .contenedor {{
            width: 100%;
            max-width: 580px;
            background: white;
            padding: 38px;
            border-radius: 24px;
            box-shadow: 0 12px 35px rgba(115, 65, 81, 0.12);
        }}

        .marca {{
            text-align: center;
            color: #b95773;
            font-size: 25px;
            font-weight: bold;
            margin-bottom: 12px;
        }}

        h1 {{
            text-align: center;
            font-size: 25px;
            margin-bottom: 12px;
        }}

        .descripcion {{
            text-align: center;
            color: #806c73;
            line-height: 1.6;
            margin-bottom: 28px;
        }}

        .servicio {{
            display: flex;
            justify-content: space-between;
            gap: 15px;
            padding: 15px 0;
            border-bottom: 1px solid #f0dce2;
        }}

        .servicio span:first-child {{
            font-weight: 600;
        }}

        .servicio span:last-child {{
            color: #b95773;
            font-weight: bold;
            white-space: nowrap;
        }}

        .total {{
            display: flex;
            justify-content: space-between;
            gap: 15px;
            margin-top: 25px;
            padding: 20px;
            border-radius: 15px;
            background: #f9e8ed;
            font-size: 19px;
            font-weight: bold;
        }}

        .total strong {{
            color: #b95773;
            white-space: nowrap;
        }}

        .nota {{
            margin-top: 20px;
            color: #806c73;
            font-size: 13px;
            line-height: 1.6;
            text-align: center;
        }}

        .botones {{
            display: flex;
            flex-direction: column;
            gap: 12px;
            margin-top: 28px;
        }}

        .boton {{
            display: block;
            text-align: center;
            text-decoration: none;
            padding: 14px 20px;
            border-radius: 30px;
            font-weight: bold;
            transition: 0.2s ease;
        }}

        .whatsapp {{
            background: #b95773;
            color: white;
        }}

        .whatsapp:hover {{
            background: #a44964;
        }}

        .volver {{
            background: #f9e8ed;
            color: #b95773;
        }}

        .volver:hover {{
            background: #f2d9e1;
        }}

        @media (max-width: 480px) {{
            .contenedor {{
                padding: 25px 19px;
            }}

            .servicio {{
                font-size: 14px;
            }}

            .total {{
                font-size: 16px;
            }}
        }}
    </style>
</head>

<body>

    <main class="contenedor">

        <div class="marca">👑 Cindy Stylo 💅</div>

        <h1>{html.escape(titulo)}</h1>

        <p class="descripcion">
            {contenido}
        </p>

    </main>

</body>
</html>"""


def crear_resultado(servicios, total):
    """Genera el detalle de la cotización."""

    filas = ""

    for servicio in servicios:
        nombre = html.escape(servicio["nombre"])
        precio = formato_pesos(servicio["precio"])

        filas += f"""
        <div class="servicio">
            <span>{nombre}</span>
            <span>{precio}</span>
        </div>
        """

    detalle = f"""
        <p class="descripcion">
            Estos son los servicios que seleccionaste:
        </p>

        {filas}

        <div class="total">
            <span>TOTAL ESTIMADO</span>
            <strong>{formato_pesos(total)}</strong>
        </div>

        <p class="nota">
            Esta cotización se calcula con los precios registrados.
            El valor de las trenzas puede variar según el peinado solicitado.
            Confirma los detalles y la disponibilidad directamente con Cindy.
        </p>

        <div class="botones">
            <a class="boton whatsapp"
               href="https://wa.me/573136705597?text=Hola%20Cindy%2C%20quiero%20consultar%20por%20una%20cita">
                📱 Consultar por WhatsApp
            </a>

            <a class="boton volver" href="/">
                Volver a Cindy Stylo
            </a>
        </div>
    """

    return crear_pagina("Tu cotización", detalle)


def crear_error(mensaje):
    """Muestra un mensaje cuando hay un error en el formulario."""

    contenido = f"""
        <p>{html.escape(mensaje)}</p>

        <div class="botones">
            <a class="boton volver" href="/#calculadora">
                Volver a la calculadora
            </a>
        </div>
    """

    return crear_pagina("Revisa tu selección", contenido)


class handler(BaseHTTPRequestHandler):

    def responder(self, contenido, estado=200):
        """Envía una respuesta HTML al navegador."""

        contenido_bytes = contenido.encode("utf-8")

        self.send_response(estado)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(contenido_bytes)))
        self.end_headers()

        self.wfile.write(contenido_bytes)

    def do_GET(self):
        """Permite acceder al endpoint mediante GET."""

        contenido = crear_error(
            "Para calcular tu cotización, selecciona los servicios "
            "desde el formulario de la página principal."
        )

        self.responder(contenido)

    def do_POST(self):
        """Recibe las opciones seleccionadas desde el formulario HTML."""

        try:
            longitud = int(self.headers.get("Content-Length", 0))

            if longitud <= 0:
                raise ValueError("No se recibieron datos del formulario.")

            datos = self.rfile.read(longitud).decode("utf-8")
            formulario = parse_qs(datos)

            seleccionados = formulario.get("servicios", [])

            servicios, total = calcular_servicios(seleccionados)

            resultado = crear_resultado(servicios, total)

            self.responder(resultado)

        except ValueError as error:
            contenido = crear_error(str(error))
            self.responder(contenido, 400)

        except Exception:
            contenido = crear_error(
                "No fue posible procesar tu cotización. "
                "Por favor, inténtalo nuevamente."
            )
            self.responder(contenido, 500)
