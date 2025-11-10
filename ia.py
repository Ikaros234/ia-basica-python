#!/usr/bin/env python3
# chat_offline.py
# Chatbot simple tipo Eliza que corre en la terminal

import re
import random
import sys

RESPONSES = [
    (re.compile(r'.*\b(hola|buenas|buenos|hey)\b.*', re.I), 
     ["¡Hola! ¿En qué puedo ayudarte?", "¿Qué tal? Cuéntame."]),
    (re.compile(r'.*\b(adiós|chao|nos vemos|hasta luego)\b.*', re.I),
     ["¡Hasta luego! Que tengas un buen día.", "Chau — cualquier cosa volvés y charlamos."]),
    (re.compile(r'.*\b(nombre|quién sos|quien sos)\b.*', re.I),
     ["Soy un bot sencillo que corre en tu terminal.", "Puedes llamarme TerminalBot."]),
    (re.compile(r'.*\b(ayud|puedes|saber|como)\b.*', re.I),
     ["Puedo responder con frases simples. ¿Qué querés saber?", "Puedo ayudarte a pensar o practicar código."]),
    (re.compile(r'.*\b(no|nada)\b.*', re.I),
     ["¿Seguro? A veces hablar ayuda.", "Bueno, si cambias de idea, escribí lo que quieras."]),
    (re.compile(r'.*\b(me siento|estoy)\b.*', re.I),
     ["¿Querés contarme por qué?", "Escucho. ¿Desde cuándo te sentís así?"]),
]

DEFAULTS = [
    "Interesante... contame más.",
    "¿Y eso qué significa para vos?",
    "Mmm. ¿Podés darme más contexto?",
    "Ahá. Sigue, por favor.",
]

def respond(line):
    line = line.strip()
    if not line:
        return "Decime algo :)"
    for pattern, replies in RESPONSES:
        if pattern.match(line):
            return random.choice(replies)
    # respuesta tipo espejo (cambia pronombres básicos)
    mirror = mirror_text(line)
    if mirror:
        return mirror
    return random.choice(DEFAULTS)

def mirror_text(text):
    # intercambio muy básico de pronombres
    replacements = [
        (r'\bsoy\b', 'eres'),
        (r'\bme\b', 'te'),
        (r'\bmi\b', 'tu'),
        (r'\bmi\b', 'tu'),
        (r'\btu\b', 'mi'),
        (r'\bme siento\b', 'te sentís'),
        (r'\bestoy\b', 'estás'),
        (r'\bnosotros\b', 'ustedes'),
        (r'\busted\b', 'yo'),
    ]
    s = text
    for pat, rep in replacements:
        s = re.sub(pat, rep, s, flags=re.I)
    if s != text:
        return "¿Por qué decís \"" + s + "\"?"
    return None

def main():
    print("=== TerminalBot (offline) ===")
    print("Escribí 'salir' para terminar.")
    try:
        while True:
            user = input("> ")
            if user.lower().strip() in ("salir", "exit", "quit", "adiós", "chao"):
                print("TerminalBot: ¡Nos vemos!")
                break
            resp = respond(user)
            print("TerminalBot:", resp)
    except (KeyboardInterrupt, EOFError):
        print("\nTerminalBot: Hasta luego.")

if __name__ == "__main__":
    main()
