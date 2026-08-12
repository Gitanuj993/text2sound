# text2sound

How to Convert text to sound using python programming language.


## Welcome to Gitanuj993
Module :  1 <br>


## Aim
To convert a text message into voice (audio) using Python.

## Description
This module demonstrates how to convert plain text into speech using the `gTTS` (Google Text-to-Speech) library. It takes a text string as input, converts it into an audio file, and saves the result as an MP3 file.

## Requirements
- Python 3.x
- `gTTS` library
- An active internet connection (gTTS uses Google's online TTS API)

## Quick Installation 

Clone the repository 
```bash
git clone git@github.com:Gitanuj993/text2sound.git

cd text2sound
```


Install the required library using pip:

```bash
pip install -r requirements.txt
```
Run the script using:

```bash
python main.py
```

## File Structure 
```txt
text2sound/
├── src/
│   └── main.py
├── requirements.txt
└── README.md
```


## Usage
Run the script using:

```bash
python main.py
```

You'll be prompted to enter:
1. The text to convert
2. A language code (optional)
3. An output filename (optional)

The corresponding MP3 file will be created in the same directory. Play it using any media player to hear the converted speech.

## Output
- **File generated:** User-defined filename (defaults to `audio1.mp3`)
- **Console output:** `Processed successfully! Audio saved as '<filename>'.` (or an error message if something goes wrong)

## Notes
- The `lang` parameter can be set to convert text into other languages (e.g., `'hi'` for Hindi, `'fr'` for French).
- Since `gTTS` relies on Google's online API, this script will not work without internet access.
- For offline text-to-speech, consider alternatives like `pyttsx3`.

## Possible Improvements
- Allow the user to choose the language and output filename via command-line arguments instead of interactive prompts.
- Support batch conversion of multiple text entries at once.
- Add a progress indicator or playback option immediately after conversion.
