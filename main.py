import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random

duration = 5
sample_rate = 44100

# Palabras organizadas por nivel
words_by_level = {
    "facil": ["casa", "perro", "gato", "agua", "libro",
              "mesa", "silla", "sol", "luna", "pan"],

    "medio": ["ventana", "escuela", "familia", "amigo", "bicicleta",
              "montaña", "ciudad", "estrella", "comida", "trabajo"],

    "dificil": ["conocimiento", "responsabilidad", "desarrollo",
                "investigacion", "medioambiente", "pensamiento",
                "oportunidad", "comportamiento", "descubrimiento",
                "independencia"]
}

# Diccionario de traducciones
traducciones = {
    "casa": "house",
    "perro": "dog",
    "gato": "cat",
    "agua": "water",
    "libro": "book",
    "mesa": "table",
    "silla": "chair",
    "sol": "sun",
    "luna": "moon",
    "pan": "bread",
    "ventana": "window",
    "escuela": "school",
    "familia": "family",
    "amigo": "friend",
    "bicicleta": "bicycle",
    "montaña": "mountain",
    "ciudad": "city",
    "estrella": "star",
    "comida": "food",
    "trabajo": "work",
    "conocimiento": "knowledge",
    "responsabilidad": "responsibility",
    "desarrollo": "development",
    "investigacion": "research",
    "medioambiente": "environment",
    "pensamiento": "thought",
    "oportunidad": "opportunity",
    "comportamiento": "behavior",
    "descubrimiento": "discovery",
    "independencia": "independence"
}

# Selección del nivel
print("Selecciona tu nivel:")
print("1. Fácil")
print("2. Medio")
print("3. Difícil")

nivel = input("Elige un nivel: ").strip().lower()

if nivel == "1" or nivel == "facil" or nivel == "fácil":
    nivel = "facil"
elif nivel == "2" or nivel == "medio":
    nivel = "medio"
elif nivel == "3" or nivel == "dificil" or nivel == "difícil":
    nivel = "dificil"
else:
    print("Nivel no válido.")
    exit()

print("Nivel seleccionado:", nivel)

recognizer = sr.Recognizer()
puntos = 0

print("¡Bienvenido al juego de traducción!")
print("Debes pronunciar la traducción en inglés.")
print("Nivel seleccionado:", nivel)

# Seleccionar 10 palabras aleatorias del nivel
for palabra in random.sample(words_by_level[nivel], 10):

    print("\nTraduce al inglés:", palabra)
    input("Presiona ENTER para hablar...")

    print("Habla ahora...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    wav.write("output.wav", sample_rate, recording)

    print("Grabación completa, ahora reconociendo...")

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(
            audio, language="en-US"
        )

        recognized = text.lower()

        print("Dijiste:", recognized)

        correcta = traducciones[palabra]

        if recognized == correcta:
            print("¡Correcto!")
            puntos += 1
        else:
            print("Incorrecto.")
            print("La respuesta correcta era:", correcta)

    except sr.UnknownValueError:
        print("No se pudo reconocer el habla.")

    except sr.RequestError as e:
        print(f"Error del servicio: {e}")

# Resultado final
print("\n¡Juego terminado!")
print("Puntaje final:", puntos, "de", 10)

if puntos == 10:
    print("¡Excelente! Todas las respuestas correctas.")
elif puntos >= 6:
    print("¡Muy bien! Sigue practicando.")
else:
    print("Puedes seguir practicando para mejorar.")