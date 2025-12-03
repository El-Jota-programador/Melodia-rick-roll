#Proyecto: Generador de audio desde cero en Python

import wave, struct, math

# Parámetros generales
muestras = 44100 #44.1kHz
amplitud = 32767

# Cada tupla es (frecuencia en Hz, duración en segundos)
melodia = [
    (261.63, 0.475),
    (293.66, 0.475),
    (349.23, 0.475),
    (293.66, 0.475),
    (440, 1.2),
    (0, 0.2249),
    (440, 1.2),
    (0, 0.2249),
    (392, 2.8499),
    (261.63, 0.475),
    (293.66, 0.475),
    (349.23, 0.475),
    (293.66, 0.475),
    (392, 1.2),
    (0, 0.2249),
    (392, 1.2),
    (0, 0.2249),
    (349.23, 1.4249),
    (329.63, 0.475),
    (293.66, 0.95)
]

# Crear el archivo WAV
with wave.open("melodia.wav", "w") as wav:
    wav.setparams((1, 2, muestras, 0, "NONE", "not compressed"))

    for frecuencia, duracion in melodia:
        for i in range(int(duracion * muestras)):
            valor = int(amplitud * math.sin(2 * math.pi * frecuencia * i / muestras))
            wav.writeframes(struct.pack("<h", valor))

print("Archivo 'melodia.wav' generado con éxito.")