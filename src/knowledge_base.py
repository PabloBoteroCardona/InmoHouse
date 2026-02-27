import json
from pathlib import Path

# Path es la forma profesional de manejar rutas en Python.
# Funciona igual en Windows, Mac y Linux sin tener que preocuparte
# por las barras invertidas de Windows vs las normales de Mac/Linux.

def cargar_json(ruta: str) -> dict:
    """
    Lee un archivo JSON del disco y lo devuelve como diccionario Python.
    
    Usamos encoding utf-8 para que los caracteres especiales del español
    como tildes y la ñ se lean correctamente.
    """
    with open(Path(ruta), "r", encoding="utf-8") as f:
        return json.load(f)


def preparar_informacion_empresa() -> str:
    """
    Lee el archivo informacion.json y convierte los datos estructurados
    en texto legible para el modelo de lenguaje.
    
    Los modelos de IA no leen JSON — leen texto. Esta función actúa
    como traductor entre el formato de datos y el formato que entiende el modelo.
    """
    datos = cargar_json("data/informacion.json")
    empresa = datos["empresa"]
    
    # Convertimos las listas en texto separado por comas
    # para que el modelo las lea de forma natural
    servicios = ", ".join(empresa["servicios"])
    zonas = ", ".join(empresa["zonas"])
    
    texto = f"""
    Nombre de la empresa: {empresa["nombre"]}
    Ciudad: {empresa["ciudad"]}
    Dirección: {empresa["direccion"]}
    Teléfono: {empresa["telefono"]}
    Email: {empresa["email"]}
    Horario: Lunes a Viernes {empresa["horario"]["lunes_viernes"]}, 
             Sábado {empresa["horario"]["sabado"]}, 
             Domingo {empresa["horario"]["domingo"]}
    Servicios: {servicios}
    Zonas donde operamos: {zonas}
    """
    return texto.strip()


def preparar_propiedades() -> str:
    """
    Lee propiedades.json y convierte cada propiedad en un bloque de texto descriptivo.
    
    Cada propiedad se separa con '---' para que el modelo pueda distinguir
    claramente dónde termina una y empieza la siguiente.
    """
    datos = cargar_json("data/propiedades.json")
    propiedades = datos["propiedades"]
    
    texto_propiedades = []
    
    for p in propiedades:
        # Convertimos los booleanos en texto descriptivo
        # True/False no tienen significado para un usuario — "con garaje" sí
        garaje = "con garaje" if p["garaje"] else "sin garaje"
        terraza = "con terraza" if p["terraza"] else "sin terraza"
        ascensor = "con ascensor" if p["ascensor"] else "sin ascensor"
        
        # El formato del precio cambia según el tipo de operación
        # Venta: precio total en euros
        # Alquiler: precio mensual
        if p["operacion"] == "Venta":
            precio_texto = f"{p['precio']:,}€"
        else:
            precio_texto = f"{p['precio']}€/mes"
        
        texto = f"""
        ID: {p['id']}
        Tipo: {p['tipo']} en {p['operacion']}
        Zona: {p['zona']} — {p['direccion']}
        Precio: {precio_texto}
        Características: {p['habitaciones']} habitaciones, {p['banos']} baño(s), {p['metros_cuadrados']}m²
        Planta {p['planta']}, {ascensor}, {garaje}, {terraza}
        Descripción: {p['descripcion']}
        """
        texto_propiedades.append(texto.strip())
    
    # Unimos todas las propiedades en un único texto
    # separadas por una línea divisoria
    return "\n---\n".join(texto_propiedades)


def obtener_conocimiento_completo() -> str:
    """
    Función principal del módulo. Combina la información de la empresa
    y el catálogo de propiedades en un único texto estructurado.
    
    Esta es la única función que el agente necesita conocer.
    El resto son funciones internas de este módulo — esto se llama encapsulación.
    """
    info_empresa = preparar_informacion_empresa()
    propiedades = preparar_propiedades()
    
    return f"""
    === INFORMACIÓN DE LA EMPRESA ===
    {info_empresa}
    
    === CATÁLOGO DE PROPIEDADES ===
    {propiedades}
    """.strip()