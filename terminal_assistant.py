import os
import subprocess
import google.generativeai as genai

# Configure the API key
# Make sure to set your GOOGLE_API_KEY environment variable
# I will assume this is set in the environment where the script is run.
if "GOOGLE_API_KEY" not in os.environ:
    print("Error: GOOGLE_API_KEY environment variable not set.")
    exit()

genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# List of destructive commands that require confirmation
DESTRUCTIVE_COMMANDS = ["rm", "mv", "dd", "mkfs", "shutdown", "reboot"]

def get_command_from_gemini(task):
    """
    Uses the Gemini API to get a command from a task description.
    """
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"You are a terminal assistant. Your task is to convert natural language commands into a single, executable shell command. Do not provide any explanation or extra text. Just the command.\n\nUser task: \"{task}\"\n\nShell command:"
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error communicating with Gemini API: {e}"

def is_destructive(command):
    """
    Checks if a command is potentially destructive.
    """
    for destructive_command in DESTRUCTIVE_COMMANDS:
        if command.strip().startswith(destructive_command):
            return True
    return False

def main():
    """
    Main function for the terminal assistant.
    """
    print("Welcome to the Terminal Assistant!")
    print("Enter your task, and I'll convert it into a shell command.")
    print("Type 'exit' or 'quit' to leave.")

    while True:
        try:
            task = input("\n> ")
        except EOFError:
            print("\nExiting.")
            break

        if task.lower() in ["exit", "quit"]:
            break

        command = get_command_from_gemini(task)

        if command.startswith("Error"):
            print(command)
            continue

        print(f"Suggested command: {command}")

        if is_destructive(command):
            try:
                confirm = input("This command seems destructive. Are you sure you want to run it? (y/n): ")
            except EOFError:
                print("\nCommand cancelled.")
                break
            if confirm.lower() != 'y':
                print("Command cancelled.")
                continue

        try:
            result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
            if result.stdout:
                print("\n--- Output ---")
                print(result.stdout.strip())
            if result.stderr:
                print("\n--- Errors ---")
                print(result.stderr.strip())
        except subprocess.CalledProcessError as e:
            print(f"\nAn error occurred while executing the command.")
            if e.stdout:
                print("\n--- Output ---")
                print(e.stdout.strip())
            if e.stderr:
                print("\n--- Errors ---")
                print(e.stderr.strip())
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
