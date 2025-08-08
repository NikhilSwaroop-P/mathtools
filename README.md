# Terminal Assistant

This is a simple terminal assistant that uses the Google Gemini API to convert natural language tasks into shell commands.

## Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Get a Google API Key:**
    -   Go to the [Google AI Studio](https://aistudio.google.com/app/apikey) and create an API key.
    -   Make sure the Gemini API is enabled for your project.

3.  **Set the environment variable:**
    -   Set the `GOOGLE_API_KEY` environment variable to your API key. You can do this in your shell's configuration file (e.g., `.bashrc`, `.zshrc`) or by running the following command in your terminal session:
        ```bash
        export GOOGLE_API_KEY="YOUR_API_KEY"
        ```
    -   Replace `"YOUR_API_KEY"` with your actual API key.

## How to Run

To start the terminal assistant, run the following command:

```bash
python terminal_assistant.py
```

You will be prompted to enter your task. The assistant will suggest a command, and for potentially destructive commands, it will ask for your confirmation before running it.

To exit the assistant, type `exit` or `quit`.
