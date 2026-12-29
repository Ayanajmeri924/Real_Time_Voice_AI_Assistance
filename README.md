# Jarvis AI Assistant

A voice assistant built in Python. It listens for a wake word, carries out built-in commands (opening websites, playing songs, reading news) and sends everything else to Google's Gemini AI, then speaks the answer.

## Features

- Wake word activation (say "google")
- Opens Google, Facebook, YouTube, LinkedIn and Wikipedia
- Plays songs listed in `musicLibrary.py`
- Reads the top 5 US news headlines
- Answers other questions using Gemini AI
- Stops when you say "go to sleep"

## APIs used

| API | Used for | Plan |
|---|---|---|
| [Gemini API](https://aistudio.google.com) | AI replies | Free tier (limited requests per minute and per day) |
| [News API](https://newsapi.org) | News headlines | Free Developer plan (for development and testing only) |
| Google Web Speech (through `SpeechRecognition`) | Speech to text | Free, no key needed in this project |

## Technologies

- Python 3.12
- `SpeechRecognition` and `PyAudio`: microphone input and speech to text
- `pyttsx3`: text to speech (works offline)
- `google-genai`: Gemini API client
- `requests`: News API calls
- `webbrowser`: opens websites and songs

## Project structure

```
main.py            Main program
musicLibrary.py    Song names and their links
requirements.txt   Required packages
README.md          Project details
```

## Requirements

- Windows (these steps use PowerShell)
- A working microphone and speakers
- An internet connection

## Setup

**1. Clone the repository**

```
git clone https://github.com/Ayanajmeri924/jarvis-ai-assistant.git
cd jarvis-ai-assistant
```

**2. Create and activate a virtual environment**

```
python -m venv myenv
.\myenv\Scripts\activate
```

**3. Install all required packages**

All packages are listed in `requirements.txt`. Install them with one command:

```
pip install -r requirements.txt
```

**4. Add your API keys**

Get your own free keys from the links above, then run:

```
setx GEMINI_API_KEY "your_gemini_key"
setx NEWS_API_KEY "your_news_api_key"
```

Close and reopen your terminal or editor so the keys are loaded.

**5. Run**

```
.\myenv\Scripts\activate
python main.py
```

## Voice commands

Say "google", wait for the reply, then say a command.

| Command | Action |
|---|---|
| "open youtube" | Opens YouTube (same for the other sites) |
| "play <song name>" | Plays a song from `musicLibrary.py` |
| "news" | Reads the headlines |
| "go to sleep" | Closes the assistant |
| Anything else | Answered by Gemini |

## Troubleshooting

- **`ModuleNotFoundError`**: activate `myenv`, then install the requirements again.
- **Error 429 from Gemini**: you reached the free limit. Wait and try again.
- **Wake word not detected**: reduce background noise and speak clearly.

## Author

Ayan Ajmeri