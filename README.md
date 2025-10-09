# AI Assistant (LOLA)

A voice-controlled AI assistant built with Python, designed to assist users with various tasks through speech recognition and natural language processing.

## Features

- **Voice Interaction**: Uses speech recognition to listen to user commands and responds via text-to-speech.
- **Time and Date**: Provides current time and date information.
- **Website Opening**: Can open websites based on user requests.
- **Question Answering**: Integrates with Google's Gemini AI to answer user questions concisely.
- **Personalized Greetings**: Remembers the user's name and provides personalized responses.
- **Continuous Interaction**: Allows users to continue asking questions or stop the session.

## Prerequisites

- Python 3.x
- A Google Gemini API key (obtain from [Google AI Studio](https://makersuite.google.com/app/apikey))
- Microphone for speech input
- Speakers or headphones for audio output

## Installation

1. Clone or download the project files to your local machine.

2. Install the required Python packages:
   ```
   pip install speechrecognition pyttsx3 google-generativeai python-dotenv
   ```

3. Create a `.env` file in the project directory and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

1. Run the assistant:
   ```
   python assistant.py
   ```

2. The assistant will introduce itself and ask for your name.

3. Interact with LOLA using voice commands such as:
   - "Hello"
   - "What time is it?"
   - "What is today's date?"
   - "Open Google"
   - "Answer my question" or "I have a question"
   - "Exit" or "Bye"

4. For questions, LOLA will use Gemini AI to provide answers in less than 50 words.

5. The GUI window (app.py) is a basic Tkinter interface and can be run separately if needed:
   ```
   python app.py
   ```

## Project Structure

- `assistant.py`: Main script containing the AI assistant logic, speech recognition, and AI integration.
- `app.py`: Basic Tkinter GUI window (currently a placeholder).
- `README.md`: This file.

## Contributing

This project is a work in progress. Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## License

This project is licensed under the MIT License.

## Author

Developed by Lakkshit Khare.

## Disclaimer

LOLA is still in development and may have limitations. The AI responses are based on an older model and might be outdated. Please bear with any mistakes or areas where assistance is not yet available.
