# InmoHouse — Asesor Virtual Inmobiliario

Agente conversacional con inteligencia artificial desarrollado para el sector inmobiliario. Permite a los clientes consultar el catálogo de propiedades, obtener información detallada y concertar visitas a través de una interfaz de chat natural e intuitiva.

## Caso de uso

Las inmobiliarias reciben diariamente las mismas consultas repetitivas — disponibilidad de pisos, precios por zona, características de cada inmueble. Este agente automatiza esas interacciones, está disponible 24/7 y mantiene el contexto de la conversación para ofrecer una experiencia personalizada.

## Tecnologías

- **Python 3.11+**
- **LangChain** — Framework para construcción de agentes conversacionales
- **Groq + LLaMA 3.3 70B** — Modelo de lenguaje de alto rendimiento, acceso gratuito
- **Streamlit** — Interfaz web interactiva
- **python-dotenv** — Gestión segura de variables de entorno

## Arquitectura
```
Usuario → Streamlit (interfaz) → ConversationChain → Groq/LLaMA
                                        ↑
                             ConversationBufferWindowMemory
                             (ventana de los últimos 10 mensajes)
                                        ↑
                              KnowledgeBase (data/*.json)
                              (catálogo de propiedades e info empresa)
```

## Estructura del proyecto
```
inmohouse/
├── .streamlit/
│   └── config.toml             # Tema visual personalizado
├── assets/
│   └── InmoHouse_Imagen.png    # Imagen principal de la interfaz
├── data/
│   ├── informacion.json        # Datos de la empresa
│   └── propiedades.json        # Catálogo de propiedades
├── src/
│   ├── __init__.py
│   ├── agente.py               # Lógica del agente y conexión con Groq
│   ├── knowledge_base.py       # Módulo de lectura y preparación de datos
│   └── memoria.py              # Configuración de la memoria conversacional
├── .env.example                # Variables de entorno necesarias
├── .gitignore
├── main.py                     # Punto de entrada — interfaz Streamlit
├── README.md
└── requirements.txt
```

## Instalación

### 1. Clona el repositorio
```bash
git clone https://github.com/tu-usuario/inmohouse.git
cd inmohouse
```

### 2. Crea el entorno virtual
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Instala las dependencias
```bash
pip install -r requirements.txt
```

### 4. Configura tu API Key
Copia el archivo de ejemplo y añade tu clave:
```bash
cp .env.example .env
```
Edita `.env` y añade tu API Key gratuita de [console.groq.com](https://console.groq.com)

### 5. Ejecuta la aplicación
```bash
streamlit run main.py
```

## Capacidades del agente

- Consulta de propiedades por zona, tipo y precio
- Información detallada de cada inmueble
- Memoria conversacional — recuerda el contexto de toda la sesión
- Derivación a la oficina cuando no tiene información suficiente
- Manejo de errores — respuestas amigables ante fallos técnicos

## Conceptos aplicados

- Agentes conversacionales con LangChain
- Memoria conversacional con ventana deslizante
- Separación de responsabilidades — datos, lógica y presentación independientes
- Gestión segura de credenciales
- Manejo de errores en producción
- Interfaces web con Streamlit

## Autor

**Pablo** — [LinkedIn](https://linkedin.com/in/tu-perfil) · [GitHub](https://github.com/tu-usuario)