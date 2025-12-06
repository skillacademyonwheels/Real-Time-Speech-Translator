import speech_recognition as sr
import pyttsx3
from googletrans import Translator  # Google Translate API

# Initialize text-to-speech engine
def speak(text, language="hi"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed of speech
    try:
        voices = engine.getProperty('voices')
        # Just try to pick a different voice if available
        if language == "en":
            engine.setProperty('voice', voices[0].id)
        else:
            if len(voices) > 1:
                engine.setProperty('voice', voices[1].id)
            else:
                engine.setProperty('voice', voices[0].id)  # fallback
        
        print(f"[TTS] ({language}) Speaking:", text)
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print("[TTS ERROR]:", e)

# Speech-to-Text: Recognize spoken language (English)
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Please speak now in English...")
        audio = recognizer.listen(source)

    try:
        print("🔍 Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US")  # Use English for speech recognition
        print(f"✅ You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
    except sr.RequestError as e:
        print(f"❌ API Error: {e}")
    return ""

# Translate text using Google Translate API
def translate_text(text, target_language="hi"):  # Default target language is Spanish (es)
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"🌍 Translated text: {translation.text}")
    return translation.text

# Display language options to the user
def display_language_options():
    print("🌍 Available translation languages: ")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")

    # User selects language
    choice = input("Please select the target language number (1-8): ")
    language_dict = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }
    
    return language_dict.get(choice, "hi")  # Default to Hindi if invalid input

# Main function to combine all steps
def main():
    # Step 1: Display language options and get user's choice
    speak("Welcome to the Speech Translator!", language="en")
    target_language = display_language_options()

    while True:
    
        # Step 2: Speech-to-Text (recognizing English speech)
        original_text = speech_to_text()
        
        if original_text:
            # Step 3: Translate to selected target language
            translated_text = translate_text(original_text, target_language=target_language)
            
            # Step 4: Text-to-Speech (Translate output and speak it)
            speak(translated_text, language= target_language)  # Speak the translation in English
            print("✅ Translation spoken out!")

            if input("Do you want to translate another sentence? (y/n): ").lower() != 'y':
                break

if __name__ == "__main__":
    main()