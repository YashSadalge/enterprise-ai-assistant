
from groq import APIError
from app.llm import generate_response
from app.memory import clear_history

def main():

    print("=" * 50)
    print("EnterpriseAI")
    print("Intelligent IT Support Assistant")
    print("=" * 50)

    print("\nAvailable commands:")
    print("exit  - Close the application")
    print("clear - Reset conversation history\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() in ("exit", "quit"):
            print("EnterpriseAI: Goodbye!")
            break

        if user_input.lower() == "help":
            print("\nAvailable commands:")
            print("exit  - Close the application")
            print("clear - Reset conversation history")
            print("help  - Show this help message\n")
            continue

        if user_input.lower() == "clear":
            clear_history()
            print("EnterpriseAI: Conversation history cleared.\n")
            continue

        if not user_input:
            print("Please enter a valid question.")
            continue

        try:
            response = generate_response(user_input)
            print(f"\nEnterpriseAI: {response}\n")

        except APIError:
            print("\nEnterpriseAI: Unable to communicate with the AI service.")
            print("Please check your connection or API configuration.\n")

        except ValueError:
            print("\nEnterpriseAI: No valid response was received.")
            print("Please try again.\n")

if __name__ == "__main__":
    main()