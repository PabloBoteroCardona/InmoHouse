import streamlit as st
from src.memoria import crear_memoria
from src.agente import crear_agente, consultar

# Configuración general de la página.
# Debe ser siempre la primera llamada a Streamlit —
# si se coloca después de cualquier otro elemento dará error.
st.set_page_config(
    page_title="InmoHouse — Asesor Virtual",
    page_icon="🏠",
    layout="centered"
)

# Estilos CSS personalizados inyectados directamente en el HTML.
# Streamlit permite esto con unsafe_allow_html=True.
# Personalizamos colores, burbujas de chat y animaciones
# para dar una identidad visual coherente con InmoHouse.
st.markdown("""
    <style>
        /* Fondo general de la aplicación */
        .stApp {
            background-color: #f0f4f8;
        }
        
        /* Fondo azul marino de la barra lateral */
        [data-testid="stSidebar"] {
            background-color: #1a3c5e;
        }
        
        /* Todos los textos de la barra lateral en blanco */
        [data-testid="stSidebar"] * {
            color: white !important;
        }
        
        /* Links de la barra lateral en azul claro */
        [data-testid="stSidebar"] a {
            color: #a8c4e0 !important;
        }
        
        /* Burbujas del usuario — azul marino con bordes asimétricos
           El border-radius asimétrico es el estilo de chat moderno
           que indica visualmente quién es el emisor del mensaje */
        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
            background-color: #1a3c5e;
            border-radius: 18px 18px 4px 18px;
            padding: 12px 18px;
            margin: 8px 0;
            animation: fadeInRight 0.3s ease;
        }
        
        /* Texto del usuario en blanco para contrastar con el fondo azul */
        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) p {
            color: white !important;
        }
        
        /* Burbujas del asistente — blancas con sombra suave */
        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
            background-color: white;
            border-radius: 18px 18px 18px 4px;
            padding: 12px 18px;
            margin: 8px 0;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            animation: fadeInLeft 0.3s ease;
        }
        
        /* Campo de texto con borde azul marino */
        [data-testid="stChatInput"] textarea {
            border: 2px solid #1a3c5e !important;
            background-color: white !important;
            box-shadow: none !important;
        }

        /* Mantener el borde azul marino al hacer foco
           Streamlit por defecto usa rojo — sobreescribimos ese color */
        [data-testid="stChatInput"] textarea:focus {
            border: 2px solid #1a3c5e !important;
            box-shadow: none !important;
            outline: none !important;
        }

        /* Sobreescribir el color primario de Streamlit a nivel global
           Esto afecta al borde de foco y otros elementos interactivos */
        * {
            --focus-color: #1a3c5e !important;
        }
        
        /* Animación de entrada para mensajes del usuario — desde la derecha */
        @keyframes fadeInRight {
            from { opacity: 0; transform: translateX(20px); }
            to   { opacity: 1; transform: translateX(0); }
        }
        
        /* Animación de entrada para mensajes del asistente — desde la izquierda */
        @keyframes fadeInLeft {
            from { opacity: 0; transform: translateX(-20px); }
            to   { opacity: 1; transform: translateX(0); }
        }
        
        /* Eliminar el fondo blanco por defecto que Streamlit
           aplica al contenido interno de los mensajes de chat */
        [data-testid="stChatMessageContent"] {
            background: transparent !important;
            box-shadow: none !important;
        }

        /* Ocultar el menú de hamburguesa, el botón Deploy
           y el footer de Streamlit para una apariencia más limpia */
        #MainMenu {
            visibility: hidden;
        }

        header[data-testid="stHeader"] {
            visibility: hidden;
        }

        footer {
            visibility: hidden;
        }
    </style>
""", unsafe_allow_html=True)

# Barra lateral con información de contacto y zonas de operación.
# Streamlit renderiza todo lo que esté dentro del bloque with st.sidebar
# en la columna izquierda de la pantalla.
with st.sidebar:
    st.markdown("### Contacto")
    st.markdown("""
    📍 Calle Alfonso I, 14  
    50003 Zaragoza  
    
    📞 +34 976 123 456  
    
    ✉️ contacto@inmohouse.es  
    
    🕐 **Horario**  
    Lunes a Viernes: 09:00 - 20:00  
    Sábado: 10:00 - 14:00  
    Domingo: Cerrado
    """)
    st.markdown("---")
    st.markdown("### Zonas")
    # Generamos la lista de zonas dinámicamente desde Python
    # para que sea fácil añadir o quitar zonas en el futuro
    zonas = ["Centro", "Delicias", "Romareda", "Actur", "Las Fuentes", "Arrabal"]
    for zona in zonas:
        st.markdown(f"- {zona}")

# Inicialización con session_state.
# Streamlit re-ejecuta todo el archivo en cada interacción del usuario.
# Sin session_state, el agente y la memoria se reiniciarían en cada mensaje.
# El patrón "if clave not in session_state" garantiza que solo
# se inicializa una vez — la primera vez que carga la página.
if "memoria" not in st.session_state:
    st.session_state.memoria = crear_memoria(k=10)

if "agente" not in st.session_state:
    st.session_state.agente = crear_agente(st.session_state.memoria)

# Mensaje inicial del asistente que ve el usuario al abrir la aplicación
if "mensajes" not in st.session_state:
    st.session_state.mensajes = [
        {
            "role": "assistant",
            "content": """Bienvenido a **InmoHouse**, su inmobiliaria de confianza en Zaragoza.

Estoy aquí para ayudarle a encontrar la propiedad ideal, ya sea para **compra o alquiler**.

Puedo informarle sobre:
- Propiedades disponibles por zona y precio
- Características detalladas de cada inmueble
- Servicios que ofrecemos
- Concertar visitas con nuestro equipo

¿En qué puedo ayudarle hoy?"""
        }
    ]

# Cabecera principal con identidad visual de InmoHouse
# Imagen principal de impacto visual.
# use_container_width=True hace que ocupe todo el ancho disponible.
st.image("assets/InmoHouse_Imagen.png", use_container_width=True)
st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)

# Renderizado del historial de mensajes.
# Este bucle redibuja todos los mensajes en cada ejecución de Streamlit.
# Los mensajes persisten gracias a session_state.mensajes.
for mensaje in st.session_state.mensajes:
    with st.chat_message(mensaje["role"]):
        st.markdown(mensaje["content"])

# Input del usuario y generación de respuesta.
# st.chat_input solo ejecuta el bloque if cuando el usuario envía un mensaje.
# El operador := (walrus) asigna y comprueba en la misma línea.
if prompt := st.chat_input("Escriba su consulta..."):

    # Guardamos el mensaje del usuario en session_state
    # para que persista en futuras ejecuciones de Streamlit
    st.session_state.mensajes.append({
        "role": "user",
        "content": prompt
    })

    # Mostramos el mensaje del usuario en pantalla
    with st.chat_message("user"):
        st.markdown(prompt)

    # Obtenemos la respuesta del agente y la mostramos.
    # st.spinner muestra un indicador de carga mientras el agente procesa.
    with st.chat_message("assistant"):
        with st.spinner(""):
            respuesta = consultar(st.session_state.agente, prompt)
        st.markdown(respuesta)

    # Guardamos la respuesta en session_state para mantener el historial
    st.session_state.mensajes.append({
        "role": "assistant",
        "content": respuesta
    })