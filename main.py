import sounddevice as sd 
import scipy.io.wavfile as wav 
import speech_recognition as sr 
import random
import time
import deepl

duration = 5 
max_errores = 3
puntaje = 0
errores = 0
sample_rate = 44100 

palabras_por_niveles = {
    "facil":["gato", "perro", "manzana", "leche", "sol"],
    "medio":["platano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil":["tecnologia","universidad","informacion", "pronunciacion", "imaginacion"]
}

print("Bienvenido al juego de pronunciar palabras!")
nivel = input("en que nivel quieres comenzar: facil, medio o dificil:").lower()

while nivel not in palabras_por_niveles:
    print("Nivel no encontrado, escribe un nivel valido!")
    nivel = input("en que nivel quieres comenzar: facil, medio o dificil:").lower()


word_list = palabras_por_niveles[nivel]
random.shuffle(word_list)
print(f"has decidido jugar en el nivel, {nivel}")
print("Veras una palabra en español, debes pronunciarla en ingles ... ")
time.sleep(2)

for word in word_list:
    print(f"la palabra es, {word}")
    print("pronuncia la palabra en ingles")
    
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype = "int16")
    sd.wait()
    wav.write("resultado.wav", sample_rate, recording)
    print("La grabacion esta completa, ahora la estamos revisando....")
    
    try:
        recognizer = sr.Recognizer()
        with sr.AudioFile("resultado.wav") as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio, language = "en").lower()
            print("Tu dijiste en ingles:", text)
            auth_key = ":fx" # replace with your key
            deepl_client = deepl.DeepLClient(auth_key)
            result = deepl_client.translate_text(text, target_lang="EN-US")
            print("La traduccion de tu palabra es:", result.text)

            if text == result:
                puntaje += 1
                print("Correcto has obtenido 1 punto")
            else:
                errores += 1
                print(f"No dijiste bien la palabra, la palabra era: {result}")
            if errores > max_errores:
                print("El juego ha terminado")
                break
    except sr.UnknownValueError:
        print("No se pudo reconocer el hablar!")
    except sr.RequestError as e:
        print(f"Error en el servicio de {e}")
