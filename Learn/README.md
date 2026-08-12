## Learn How It Works

1. **Import the library** “ `gTTS` is imported to access the text-to-speech functionality.
2. **Get text input**“ The script prompts the user to type the message they want converted to speech.
3. **Validate input** “ If the user enters nothing (or only spaces), the script prints an error and stops.
4. **Get language input** “ The user can optionally enter a language code (e.g. `hi`, `fr`); pressing Enter defaults to English (`en`).
5. **Get filename input** “ The user can optionally choose an output filename; pressing Enter defaults to `audio1.mp3`. If the filename doesn't end in `.mp3`, it's added automatically.
6. **Create the TTS object** “ `gTTS(text=text, lang=lang)` creates an object configured with the chosen text and language.
7. **Save the audio (with error handling)** “ `tts.save(filename)` sends the text to Google's TTS engine and saves the generated speech as an MP3 file. Any errors (e.g. no internet, invalid language code) are caught and reported instead of crashing the script.
8. **Confirmation message** “ A success message is printed once the audio file is created, showing the saved filename.
9. **`if __name__ == "__main__":`** “ Ensures `text_to_speech()` only runs when the script is executed directly, not when imported as a module elsewhere.
