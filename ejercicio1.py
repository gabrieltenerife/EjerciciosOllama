import ollama
from ollama import chat

# Inicializar el historial de conversación
messages = []

# Bucle principal
while True:
    pregunta = input("hazme una pregunta \n")
    
    if "fin" in pregunta:
        print("Fin de la conversación.")
        break

    # Agregar la pregunta del usuario al historial
    messages.append({"role": "user", "content": pregunta})

    # Llamar al modelo con el historial
    stream = chat(
        model='qwen3:8b',
        messages=messages,
        stream=True,
    )

    in_thinking = False
    content = ''

    # Capturar la respuesta del modelo
    for chunk in stream:
        if chunk.message.thinking:
            if not in_thinking:
                in_thinking = True
                print("\n\nThinking:")
            print(chunk.message.thinking, end='', flush=True)
        elif chunk.message.content:
            if in_thinking:
                in_thinking = False
                print("\n\nAnswer:\n", end='', flush=True)
            print(chunk.message.content, end='', flush=True)
            content += chunk.message.content

    # Agregar la respuesta del modelo al historial
    messages.append({"role": "assistant", "content": content})
    print("\n")
