from json import JSONDecodeError
from ollama import chat
import json
from pydantic import ValidationError

"""
Ejercicio 5 -> k-shot prompting
Vamos a obligar al modelo a que responda con el patrón que esperamos.
Si queremos conectar nuestro modelo con algún software ya existente, esta conexión tendrá que seguir
una estructura esperada (json/xml), y no podemos arriesgarnos a que el LLM devuelva algo en una estructura incorrecta y el sistema de error
o se caiga.
El k-shot promprting es muy útil para asegurarnos que la respuesta es la correcta, asociando al prompt unos cuantos ejemplos
de la estructura de la salida.
Ya hemos visto la importancia de usar prompts concretos y explicativos, pero en este caso
escribe un prompt (mejores juegos de consola de la historia), pero añadiendo a él,
3 o 4 ejemplos de la estructura esperada.
¿Es más eficaz esto que la reflexión?
"""

MODELO = ""
PROMPT_SISTEMA=""

import ollama
from ollama import chat


pregunta = input("hazme una pregunta \n")


while "fin" not in pregunta:

    stream = chat(
    model='qwen3:8b',
    messages=[
        {'role': 'user', 'content': pregunta},
        {"role" : "system", "content": """
         Responde exclusivamente en formato JSON válido. No incluyas texto fuera del JSON.

La estructura debe ser:
{
  "juegos": [
    {
      "titulo": "string",
      "consola": "string",
      "año": "number",
      "genero": "string",
      "puntuacion": "number (0-10)"
    }
  ]
}

A continuación tienes ejemplos de la estructura esperada:

Ejemplo 1:
{
  "juegos": [
    {
      "titulo": "The Legend of Zelda: Ocarina of Time",
      "consola": "Nintendo 64",
      "año": 1998,
      "genero": "Aventura",
      "puntuacion": 10
    }
  ]
}

Ejemplo 2:
{
  "juegos": [
    {
      "titulo": "God of War",
      "consola": "PlayStation 4",
      "año": 2018,
      "genero": "Acción",
      "puntuacion": 9.8
    }
  ]
}

Ejemplo 3:
{
  "juegos": [
    {
      "titulo": "Halo: Combat Evolved",
      "consola": "Xbox",
      "año": 2001,
      "genero": "Shooter",
      "puntuacion": 9.7
    }
  ]
}

Ejemplo 4:
{
  "juegos": [
    {
      "titulo": "Super Mario Bros.",
      "consola": "NES",
      "año": 1985,
      "genero": "Plataformas",
      "puntuacion": 9.5
    }
  ]
}
         """}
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