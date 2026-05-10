# J.A.R.V.I.S - Just A Rather Very Intelligent System

An AI-powered voice assistant with full PC control capabilities, built with Groq AI and DeepSeek integration.

## Features

- 🤖 **Groq AI Brain** (FREE — no card needed)
- 🎤 **Voice Input** (sounddevice — no PyAudio needed)
- 🔊 **Voice Output** (pyttsx3)
- 💻 **Full PC Control**
- 🌐 **Real-time Web Search & Weather**
- 🌍 **Multilingual Support**

## Quick Start

### Prerequisites
- Python 3.8+
- Microphone and speakers
- Internet connection

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/jarvis.git
   cd jarvis
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### API Setup

#### For J.A.R.V.I.S (main.py) - Groq AI
1. Get your FREE Groq API key: https://console.groq.com
2. Sign up → API Keys → Create API Key → Copy it
3. Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

#### For Shrike (Shrike.py) - DeepSeek AI
1. Get your DeepSeek API key
2. Add to `.env`:
   ```
   DEEPSEEK_API_KEY=your_deepseek_api_key_here
   ```

### Running the Assistant

```bash
python main.py
```

Or for the alternative version:
```bash
python Shrike.py
```

## Configuration

Edit the settings in `main.py`:

- `JARVIS_NAME`: Assistant's name
- `USER_NAME`: Your name
- `VOICE_OUT`: Enable/disable voice output
- `VOICE_IN`: Enable/disable voice input
- `MIC_SECONDS`: Max listening time
- `SAMPLE_RATE`: Audio quality

## Voice Commands

The assistant can understand various commands including:
- Web searches
- System control
- Weather queries
- General conversation

## Troubleshooting

- **Voice not working**: Check microphone permissions and audio drivers
- **API errors**: Verify your API keys in `.env`
- **Dependencies**: Ensure all packages are installed correctly

## License

[Add your license here - MIT, GPL, etc.]

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Disclaimer

This project is for educational purposes. Use responsibly and ensure compliance with API terms of service.