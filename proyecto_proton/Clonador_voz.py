import os
import torch
from TTS.api import TTS

# Coqui XTTS requiere aceptar sus términos de uso.
# Hacemos esto por código para que no se pause la consola.
os.environ["COQUI_TOS_AGREED"] = "1"

# Verificamos que la RTX 4060 esté lista para trabajar
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Gideon reportando: Inicializando modelo en {device.upper()}...")

# Carga del modelo XTTS v2 (La primera vez tardará unos minutos en descargar el modelo pesado)
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)

# Aquí configuras tu texto y tus archivos
texto_capitulo = "El Rey Curré no había envejecido ni un solo día desde aquel amanecer en 1499. Soltó una carcajada estrepitosa que sacudió los altavoces de todo el planeta."

# Generamos el audio
# Necesitas un archivo .wav tuyo de buena calidad de unos 10-15 segundos como 'tu_voz_referencia.wav'
print("Procesando síntesis de voz...")
tts.tts_to_file(
    text=texto_capitulo,
    speaker_wav="tu_voz_referencia.wav", 
    language="es",
    file_path="render_prueba.wav"
)

print("¡Audio generado con éxito y sin consumir créditos de API!")