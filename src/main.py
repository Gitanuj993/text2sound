
from gtts import gTTS

def text_to_speech():
    # Take text input from the user
    text = input("Enter the text you want to convert to speech: ")

    if not text.strip():
        print("Error: No text entered. Please try again.")
        return

    # Take language input (optional, defaults to English)
    lang = input("Enter language code (press Enter for default 'en'): ").strip()
    if not lang:
        lang = 'en'

    # Take output filename (optional, defaults to audio1.mp3)
    filename = input("Enter output filename (press Enter for default 'audio1.mp3'): ").strip()
    if not filename:
        filename = "audio1.mp3"
    elif not filename.endswith(".mp3"):
        filename += ".mp3"

    try:
        tts = gTTS(text=text, lang=lang)
        tts.save(filename)
        print(f"Processed successfully! Audio saved as '{filename}'.")
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please check your internet connection and language code, then try again.")


if __name__ == "__main__":
    text_to_speech()
