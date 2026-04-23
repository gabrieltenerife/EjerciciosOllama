from ollama import chat
import json


MODELO = "llama3.2:3b"


"""
Ejercicio 4 -> Extracción de información
Una de los usos que le damos a los LLM es ser capaces de resumir textos e identificar los valores
importantes en un texto.
Por ejemplo, haced que el LLM sea un experto en bases de datos, y que cuando le demos
un enunciado de un ejercicio de bases de datos, sea capaz de identificar los atributos, las entidades
y las relaciones, y que las devuelva en un formato en concreto.
El formato puede ser JSON (ejercicios anteriores), XML, texto plano, en csv...
Similar al ejercicio 2, llevad un conteo de las veces que se ha hecho mal.
"""

import ollama
from ollama import chat


pregunta = input("hazme una pregunta \n")


while "fin" not in pregunta:

    stream = chat(
    model='qwen3:8b',
    messages=[
        {'role': 'user', 'content': pregunta},
        {"role" : "system", "content": """Eres un expertoexperto en bases de datos, y en base a el enunciado de un ejercicio de bases de datos en texto plano, debes de identificar los atributos, las entidades
        y las relaciones, y que devolverlas en formato Json"""}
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
