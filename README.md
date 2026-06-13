# Simple Python Chatbot 🤖

A beginner-friendly rule-based chatbot built using Python dictionaries. It matches user input to predefined responses and replies accordingly.

## Features

- Simple dictionary-based response system
- Case-insensitive input matching
- Exit command to gracefully end the conversation
- Fallback message for unrecognized inputs

## How It Works

The chatbot uses a Python dictionary where keys are possible user inputs and values are the bot's responses. When the user types something, the program:

1. Converts the input to lowercase
2. Checks if it exists as a key in the `responses` dictionary
3. Prints the matching response, or a default fallback message if no match is found

## Supported Commands

| Input | Response |
|-------|----------|
| `hi` | Hello! |
| `hello` | Hi there! |
| `how are you` | I'm just a bot, i am always fine! |
| `what is your name` | I am a simple chatbot. |
| `help` | how can i help you |
| `bye` | Goodbye! |
| `exit` | Exits the chatbot |

## Requirements

- Python 3.x (no external libraries required)

## Usage

1. Save the code in a file named `chatbot.py`
2. Run it using the command:

```bash
python chatbot.py
```

3. Type any of the supported commands listed above
4. Type `exit` to quit the chatbot

## Example Run

```
Chatbot: Hello! Can I Help You--  (Type 'exit' to quit)
You: hi
Chatbot: Hello!
You: how are you
Chatbot: I'm just a bot, i am always fine!
You: exit
Chatbot: Bye! Have a nice day!
```

## Limitations

- Only responds to exact predefined phrases
- No natural language understanding
- Cannot handle spelling mistakes or variations in phrasing

## Future Improvements

- Add support for partial matches and keyword detection
- Use NLP libraries (like NLTK or spaCy) for smarter responses
- Add a GUI using pyqt6 or a web interface using Flask
- Expand the response dictionary with more conversational topics

## License

This project is open-source and free to use for learning purposes.

## Author

Created as a simple beginner project to demonstrate dictionary usage in Python.