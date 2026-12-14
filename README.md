# 🎙️ Dictée Vocale Universelle en 1 Touche (Whisper Local)

Un outil universel pour Windows qui vous permet de dicter n'importe quel texte à la voix plutôt que de le taper au clavier, partout sur votre ordinateur (Word, WhatsApp, Discord, e-mails, navigateur, bloc-notes, etc.).

## 🚀 Comment l'utiliser ?

1. Double-cliquez sur **`Lancer_Dictee.bat`**.
2. Au premier lancement, il télécharge le modèle léger Whisper (quelques secondes).
3. Dès que le message **`🟢 Système prêt !`** s'affiche :
   - Cliquez dans n'importe quel champ de texte (sur Discord, Word, dans un e-mail ou sur le web).
   - **Maintenez la touche `F8` enfoncée** (un petit bip aigu retentit).
   - **Parlez naturellement** dans votre micro.
   - **Relâchez la touche `F8`** (un bip grave retentit).
4. Le texte est transcrit instantanément et **s'écrit tout seul à l'endroit de votre curseur** !

## ⚙️ Personnalisation (dans `app.py`)

Vous pouvez ouvrir `app.py` dans un éditeur de texte pour adapter :
- **La touche déclencheur :** par défaut `KEY_TRIGGER = "f8"`. Vous pouvez la changer pour `f9`, `caps lock`, etc.
- **La taille du modèle :**
  - `"tiny"` : ultra-rapide (idéal si vous voulez une réponse quasi-instantanée).
  - `"base"` (défaut) : le meilleur compromis entre vitesse et précision en français.
  - `"small"` : précision maximale (nécessite un peu plus de calcul).
- **Le filtre anti-bruit :** le paramètre `vad_filter=True` coupe automatiquement les respirations et les bruits parasites en arrière-plan.

## 🔒 100% Privé et Hors-Ligne
Le modèle tourne entièrement en local sur votre processeur. Aucun son ni enregistrement n'est envoyé sur Internet.

## 🛠️ Technologies utilisées
- **Python** & **Faster-Whisper** (modèle Speech-to-Text local `int8` avec filtre VAD)
- **sounddevice**, **keyboard**, **pyautogui**, **pyperclip**

## 👤 Auteur
Agent IA conçu et développé par **Coulibaly Massirima Aboubakar Patrick**

- 📧 Email : `massirima23@gmail.com`
- 🔗 LinkedIn : [Coulibaly Massirima Aboubakar Patrick](https://www.linkedin.com/in/massirima-aboubakar-patrick-coulibaly-0463b32bb/)
