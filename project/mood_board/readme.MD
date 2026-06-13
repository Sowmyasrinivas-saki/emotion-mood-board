# Emotion-Based Music Mood Board

A Python application that detects your emotional state from text input and generates a personalized visual experience with mood-matched colors, AI-generated poetry, and Spotify playlist suggestions.

## Features

- **Sentiment Analysis**: Uses VADER sentiment analyzer to detect emotions from text input
- **Dynamic Color Visualization**: Displays emotion-matched color palettes using tkinter Canvas
- **AI-Generated Poetry**: Integrates Groq LLM API to generate 4-line poems reflecting the detected emotion
- **Playlist Recommendations**: Suggests Spotify playlist vibes based on mood
- **Interactive UI**: Clean tkinter interface for real-time mood detection and visualization

## Tech Stack

- **Python 3.11+**
- **tkinter** - GUI framework (built-in)
- **VADER Sentiment Analysis** - Emotion detection from text
- **Groq LLM API** - AI poem generation
- **python-dotenv** - Environment variable management

## Project Structure

```
mood_board/
├── main.py           # Main tkinter UI and event handling
├── sentiment.py      # VADER emotion detection logic
├── poem_gen.py       # Groq API integration for poem generation
├── mood_data.py      # Emotion-to-color and emotion-to-playlist mappings
├── .env              # API keys (not committed)
└── requirements.txt  # Dependencies
```

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Sowmyasrinivas-saki/emotion-mood-board
   cd mood_board
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set up your Groq API key:
   - Sign up at https://console.groq.com
   - Get your free API key
   - Create a `.env` file in the project root:
     ```
     GROQ_API_KEY=your_api_key_here
     ```

4. Run the application:
   ```bash
   python main.py
   ```

## How It Works

1. **Type your mood** - Enter text describing how you feel in the input box
2. **Click "Show Mood"** - The app analyzes your text and detects the emotion
3. **View the results** - See:
   - A color palette matching your emotional state
   - An AI-generated poem reflecting that emotion
   - A personalized Spotify playlist suggestion

## Emotions & Color Mapping

| Emotion | Colors                        | Example                    |
| ------- | ----------------------------- | -------------------------- |
| Happy   | Yellow, Orange, Red-Orange    | "I feel amazing!"          |
| Calm    | Sky Blue, Light Blue, Cyan    | "I'm relaxed and peaceful" |
| Neutral | Gray variations               | "It's an ordinary day"     |
| Sad     | Dark Blue, Royal Blue, Navy   | "I feel down"              |
| Angry   | Crimson, Orange-Red, Dark Red | "I'm frustrated"           |

## Learning Objectives

This project demonstrates:

- **Sentiment Analysis**: Understanding how to process and classify emotions from text
- **API Integration**: Working with external LLM APIs (Groq)
- **GUI Development**: Building interactive interfaces with tkinter
- **Project Structure**: Organizing code into modular, reusable components
- **Environment Management**: Secure handling of API keys with .env files

## Future Enhancements

- Spotify API integration for actual playlist generation
- Machine learning model for more nuanced emotion detection
- Voice input support
- Emotion history tracking
- Custom color palette creation

## License

MIT License - feel free to use this for learning and projects

## Author

Built as a Python learning project during placement preparation.
