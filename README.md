# Gemini CLI Assistant

A simple, secure, and lightweight command-line interface that allows you to chat with Google's Gemini AI directly from your terminal. This project demonstrates best practices for managing API keys securely using `.env` files.

## Features
* **Secure Credential Handling:** Uses `python-dotenv` to keep your API keys out of your source code.
* **Conversational Memory:** Uses the `genai.Client` chat session feature to maintain context throughout the conversation.
* **Simple Interface:** A clean, loop-based CLI for quick interactions.

## Prerequisites
* Python 3.9 or higher.
* A [Google AI Studio API Key](https://aistudio.google.com/).

## Setup Instructions

### 1. Clone the repository
```bash
git clone [https://github.com/yourusername/your-repo-name.git](https://github.com/yourusername/your-repo-name.git)
cd your-repo-name
