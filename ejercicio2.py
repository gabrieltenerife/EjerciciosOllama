from ollama import chat
import json
from pydantic import BaseModel

MODELO = "llama3.2:3b"

"""
Ejercicio 2 -> Extracción de información
Haced que el modelo reciba una frase con una estructura concreta, y la traduzca a json únicamente.
Por ejemplo, que reciba frases del estilo "Mi gato se llama rayitas, pesa 4 kilos y es naranja"
Y devuelva un json del estilo 
{
"gatito":"rayitas",
"kilos":4,
"color":"Naranja"
}

Hacedlo en dos partes:
1 - Conseguid primero que os devuelve un string con la estructura que queréis.
2 - Usad Pydantic, o json_schema para validar la salida. Si la salida no es correcta,
volved a pedidle al LLM que genere el json, así hasta que acierte.
"""



PROMPT_SISTEMA = ""

prompt = """
"""
class Botella(BaseModel):
     liquido: str
     cantidad: int

"""¿Recordáis Pydantic (https://docs.pydantic.dev/latest/)?"""
def recordarPydantic():


    botella = '{ "liquido":"agua", "cantidad":500}'

    print(Botella.model_validate_json(botella)) # ok
    try:
        print(Botella.model_validate_json("{}")) # excepcion
    except Exception as e:
        print(f" Error al validar el json {e}")

recordarPydantic()

#---------------------------------------------------------------------------

import ollama
from ollama import chat


pregunta = input("hazme una pregunta \n")
instrucciones = """Vas a recibir un texto natural y debes de extraer la informacion y devolver un json con la siguiente extructura: { "liquido":"x", "cantidad":"y"} donde x e y seran los datos a rellenar. Y solo puede ser un numero"""


while "fin" not in pregunta:

    stream = chat(
    model='qwen3:8b',
    messages=[
        {'role': 'user', 'content': pregunta},
        {"role" : "system", "content": instrucciones}
        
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

    print(Botella.model_validate_json(content))
    print("\n")
    pregunta = input("hazme una pregunta \n")




# Posible estructura del ejercicio.
# # Contador que hay que aumentar en 1 si el LLM no consigue parsear la salida a un JSON correctamente.
# VECES_INTENTADO = 1
#
#
# def comprobarSalida(salida):
#     try:
#       # todo
#     except Exception as e:
#         print("Salida incorrecta, reintentando...")
#         print(e)
#         return False
#     return True
#
#
# def hablarConChat(prompt):
#     global VECES_INTENTADO
#
#     response = # todo: obtener respuesta del chat
#
#     while not comprobarSalida(response["message"]["content"]):
#         VECES_INTENTADO += 1
#        # todo: modificar prompt
#
#
#         response = # todo
#
#
# hablarConChat(prompt)