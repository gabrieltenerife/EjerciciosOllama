from ollama import chat
import json

MODELO = "llama3.2:3b"


"""
Ejercicio 3 -> Analizador de sentimientos
Haced que el modelo actúe como un analizador de sentimientos.
Esto quiere decir que a vuestro prompt, tendría que concretar si es positivo, negativo, neutral....
Estableced vosotros las categorías posibles.
Probad distintos modelos, ¿cuál es mejor, en vuestra opinión?
"""

PROMPT_SISTEMA = ""


import ollama
from ollama import chat


pregunta = input("hazme una pregunta \n")


while "fin" not in pregunta:

    stream = chat(
    model='qwen3:8b',
    messages=[
        {'role': 'user', 'content': pregunta},
        {"role" : "system", "content": "Eres un analizador de sentimientos, apartir del texto obtenido unicamente debes de entregar porcentajes hasta completar un 100% para los siguientes sentimientos: positivo, negativo, neutral "}
        ],
    stream=True,
    )

    in_thinking = False
    content = ''
    thinking = ''

    for chunk in stream:
    
        if chunk.message.thinking:
            if not in_thinking:
                in_thinking = True
            
            # accumulate the partial thinking 
            thinking += chunk.message.thinking

        elif chunk.message.content:
            if in_thinking:
                in_thinking = False
                print('\n\nAnswer:\n', end='', flush=True)
            print(chunk.message.content, end='', flush=True)
            # accumulate the partial content
            content += chunk.message.content

    # append the accumulated fields to the messages for the next request
    new_messages = [{ "role": 'assistant', thinking: thinking, content: content }]

    print("\n")
    pregunta = input("hazme una pregunta \n")
