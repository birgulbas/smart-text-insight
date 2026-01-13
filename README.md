## Smart Text Insight Engine
The main goal of this project is to extract meaningful keywords from a given text using TF-IDF instead of simple word frequency counting.

This project was created as a learning-oriented step toward AI and NLP concepts while maintaining clean code structure and best practices.

## Features
- Read and process raw text files
- Text preprocessing (lowercasing, cleaning, stop-word removal)
- Keyword extraction using TF-IDF
- User-defined number of keywords
- Modular project structure
- Virtual environment (venv) usage for dependency isolation

## How It Works (Concept Overview)

Unlike basic text analyzers that only count word frequency, this project uses TF-IDF (Term Frequency – Inverse Document Frequency).

TF-IDF evaluates:
- How important a word is within the text
- How unique that word is compared to common language usage

This allows the system to extract contextually meaningful keywords, not just the most repeated ones.

## Project Structure
smart-text-insight/
│
├── main.py # Entry point of the application
├── analysis.py # TF-IDF keyword extraction logic
├── processing.py # Text preprocessing functions
├── reading_text_file.py # File reading utility
├── sample-text.txt # Sample input text
├── requirements.txt # Project dependencies
└── README.md # Project documentation

## Technologies Used
- Python 3.12+
- scikit-learn
- nltk
- Virtual Environment (venv)