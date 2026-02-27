from langchain.memory import ConversationBufferWindowMemory

# ConversationBufferWindowMemory mantiene un historial de los últimos k
# intercambios de la conversación. A diferencia de guardar toda la historia,
# la ventana deslizante evita que el prompt crezca indefinidamente
# y consuma demasiados tokens en conversaciones largas.


def crear_memoria(k: int = 10) -> ConversationBufferWindowMemory:
    """
    Crea y configura la memoria conversacional del agente.

    Args:
        k: Número de intercambios que el agente recuerda.
           Con k=10 es suficiente para una conversación inmobiliaria fluida
           sin consumir demasiados tokens en cada petición al modelo.

    Returns:
        ConversationBufferWindowMemory configurada y lista para usar.
    """
    return ConversationBufferWindowMemory(
        k=k,
        # Nombre con el que el agente accede al historial internamente.
        # Debe coincidir con el MessagesPlaceholder definido en el prompt.
        memory_key="chat_history",
        # Devuelve objetos Message estructurados en lugar de texto plano.
        # Necesario para que LangChain procese correctamente el historial.
        return_messages=True
    )