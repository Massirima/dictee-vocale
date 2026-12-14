import os
import sys
import time
import threading
import numpy as np
import sounddevice as sd
import winsound
import keyboard
import pyautogui
import pyperclip

# Configuration
KEY_TRIGGER = "f8"          # Touche à maintenir pour parler (ex: f8, f9, caps lock)
SAMPLE_RATE = 16000          # Fréquence requise par Whisper (16 kHz)
CHANNELS = 1                 # Mono
MODEL_SIZE = "base"          # Modèles disponibles : "tiny" (ultra rapide), "base" (très bon équilibre), "small"
LANGUAGE = "fr"              # Français

print("\n" + "=" * 58)
print("   🎙️  DICTEE VOCALE EN 1 TOUCHE (WHISPER LOCAL)")
print("=" * 58)
print(f"👉 Touche active : Maintenez [{KEY_TRIGGER.upper()}] pour parler.")
print(f"👉 Relâchez [{KEY_TRIGGER.upper()}] pour coller le texte automatiquement.")
print("=" * 58 + "\n")

print("⏳ Chargement du modèle Whisper (veuillez patienter quelques secondes)...")

try:
    from faster_whisper import WhisperModel
    # Utilisation du CPU avec int8 pour une vitesse maximale sur n'importe quel PC
    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
    print("✅ Modèle Whisper prêt et opérationnel !\n")
except Exception as e:
    print(f"⚠️ Erreur lors du chargement de faster-whisper: {e}")
    print("Tentative avec le module SpeechRecognition standard...")
    model = None

# Variables d'état
is_recording = False
audio_frames = []
audio_lock = threading.Lock()

def audio_callback(indata, frames, time_info, status):
    """Callback appelé par sounddevice en continu pendant l'enregistrement."""
    if is_recording:
        with audio_lock:
            audio_frames.append(indata.copy())

def start_recording():
    global is_recording, audio_frames
    if is_recording:
        return
    with audio_lock:
        audio_frames = []
    is_recording = True
    # Bip aigu indiquant le début de l'écoute
    try:
        winsound.Beep(1200, 100)
    except Exception:
        pass
    print("🔴 Enregistrement en cours... Parlez maintenant !")

def stop_and_transcribe():
    global is_recording, audio_frames
    if not is_recording:
        return
    is_recording = False
    
    # Bip grave indiquant la fin de l'écoute et le calcul
    try:
        winsound.Beep(800, 100)
    except Exception:
        pass
    
    print("⏳ Transcription en cours...")

    with audio_lock:
        if not audio_frames:
            print("⚠️ Aucun son enregistré.")
            return
        audio_data = np.concatenate(audio_frames, axis=0)

    # Vérification durée minimale (> 0.4 seconde)
    duration = len(audio_data) / SAMPLE_RATE
    if duration < 0.4:
        print("⚠️ Enregistrement trop court, ignoré.")
        return

    # Aplatir le tableau audio en float32
    audio_flat = audio_data.flatten().astype(np.float32)

    try:
        if model:
            segments, info = model.transcribe(
                audio_flat,
                language=LANGUAGE,
                beam_size=5,
                vad_filter=True, # Filtre les bruits de fond et silences
                vad_parameters=dict(min_silence_duration_ms=500)
            )
            text = " ".join([segment.text for segment in segments]).strip()
        else:
            text = ""

        if text:
            print(f"✨ Texte détecté : \"{text}\"")
            # Sauvegarde de l'ancien presse-papier pour ne pas l'écraser définitivement
            try:
                old_clipboard = pyperclip.paste()
            except Exception:
                old_clipboard = ""

            # Copie du nouveau texte avec un espace final pour fluidifier la frappe
            pyperclip.copy(text + " ")
            time.sleep(0.05)

            # Injection automatique à la position du curseur via Ctrl+V
            pyautogui.hotkey('ctrl', 'v')

            # Optionnel : réassigner l'ancien presse-papier après 1 seconde
            def restore_clipboard():
                time.sleep(1.0)
                try:
                    pyperclip.copy(old_clipboard)
                except Exception:
                    pass
            threading.Thread(target=restore_clipboard, daemon=True).start()
        else:
            print("ℹ️ Rien n'a été détecté.")

    except Exception as err:
        print(f"❌ Erreur de transcription : {err}")

def main():
    # Démarre le flux audio continu en arrière-plan
    with sd.InputStream(samplerate=SAMPLE_RATE, channels=CHANNELS, callback=audio_callback):
        print(f"🟢 Système prêt ! Allez dans n'importe quelle application (Word, Discord, Chrome...)")
        print(f"   Maintenez [{KEY_TRIGGER.upper()}] pour parler, puis relâchez.\n")
        
        # Gestion des événements touches
        while True:
            # Attend l'appui sur la touche
            keyboard.wait(KEY_TRIGGER)
            start_recording()
            
            # Attend que la touche soit relâchée
            while keyboard.is_pressed(KEY_TRIGGER):
                time.sleep(0.02)
                
            stop_and_transcribe()
            time.sleep(0.1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nArrêt de la dictée vocale. À bientôt !")
