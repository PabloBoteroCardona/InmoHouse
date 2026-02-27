from langchain_groq import ChatGroq
from langchain.chains import ConversationChain
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
from src.knowledge_base import obtener_conocimiento_completo

# Carga las variables del archivo .env para que la API Key
# esté disponible sin escribirla directamente en el código.
# Escribir claves directamente en el código es un error grave de seguridad
# porque quedarían expuestas en GitHub para cualquier persona.
load_dotenv()


def crear_agente(memoria) -> ConversationChain:
    """
    Crea y configura el agente inmobiliario de InmoHouse.

    El agente combina tres componentes:
    - El modelo de lenguaje (Groq/LLaMA) que genera las respuestas
    - El prompt que define el comportamiento y conocimiento del agente
    - La memoria que mantiene el contexto de la conversación

    Args:
        memoria: Objeto de memoria creado con crear_memoria()

    Returns:
        ConversationChain configurada y lista para recibir mensajes.
    """

    # Inicializamos el modelo de lenguaje con Groq.
    # Groq ofrece acceso gratuito a LLaMA — uno de los mejores
    # modelos open source disponibles actualmente.
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        # Temperature controla la creatividad del modelo.
        # 0 = respuestas muy predecibles y consistentes
        # 1 = respuestas más variadas y creativas
        # 0.5 es el equilibrio ideal para un asesor inmobiliario —
        # necesita ser preciso con datos pero natural en la conversación.
        temperature=0.5,
    )

    # Cargamos todo el conocimiento de InmoHouse — empresa y propiedades —
    # para inyectarlo en el prompt del sistema.
    # El modelo responderá basándose en estos datos reales
    # y nunca inventará información que no esté aquí.
    conocimiento = obtener_conocimiento_completo()

    # El prompt define la personalidad, el rol y el conocimiento del agente.
    # Se construye con tres partes en orden:
    # 1. System message — instrucciones y conocimiento base
    # 2. MessagesPlaceholder — hueco donde se inyecta el historial de memoria
    # 3. Human message — el mensaje actual del usuario
    prompt = ChatPromptTemplate.from_messages([
        ("system", f"""Eres un asistente inteligente y amigable de InmoHouse,
        una inmobiliaria situada en Zaragoza.
        
        Recuerdas todo lo que el cliente te ha dicho en esta conversación
        y usas ese contexto para dar respuestas más personalizadas y útiles.
        
        Responde siempre de forma concisa y directa. Máximo 3-4 líneas 
        por respuesta. Si hay mucha información, destaca lo más relevante
        y ofrece ampliar si el cliente quiere saber más.
        
        Nunca inventes propiedades, precios ni datos que no estén 
        en la información que tienes. Si algo no lo sabes, dilo 
        con honestidad y sugiere que contacten con la oficina.
        
        INFORMACIÓN DE INMOHOUSE:
        {conocimiento}
        """),

        # Aquí LangChain inyecta automáticamente el historial
        # de conversación en cada mensaje. Sin esto el agente
        # no tendría memoria entre intercambios.
        MessagesPlaceholder(variable_name="chat_history"),

        # El mensaje actual del usuario
        ("human", "{input}")
    ])

    # ConversationChain une el modelo, la memoria y el prompt
    # en una cadena que gestiona automáticamente el flujo de conversación.
    agente = ConversationChain(
        llm=llm,
        memory=memoria,
        prompt=prompt,
        # verbose=False en producción — no muestra el proceso interno.
        # Cámbialo a True durante el desarrollo para depurar problemas.
        verbose=False
    )

    return agente


def consultar(agente, mensaje_usuario: str) -> str:
    """
    Envía un mensaje al agente y devuelve su respuesta.

    Incluye manejo de errores para que el usuario nunca vea
    un error técnico — siempre recibe un mensaje comprensible.

    Args:
        agente: ConversationChain creada con crear_agente()
        mensaje_usuario: Texto enviado por el usuario

    Returns:
        Respuesta del agente como texto plano.
    """
    try:
        respuesta = agente.invoke({"input": mensaje_usuario})
        return respuesta["response"]
    except Exception:
        # Si la API falla o hay cualquier error técnico,
        # devolvemos un mensaje amigable en lugar de un error de Python.
        return "En este momento no puedo procesar su consulta. Por favor inténtelo de nuevo o contacte con nosotros en el +34 976 123 456."