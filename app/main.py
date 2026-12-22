from app.llm import generate_response


def main():

    print("=" * 50)
    print("EnterpriseAI")
    print("Intelligent IT Support Assistant")
    print("=" * 50)

    print("Type 'exit' to close the application.\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() == "exit" or user_input.lower() == "quit":
            print("EnterpriseAI: Goodbye!")
            break

        if not user_input:
            print("Please enter a valid question.")
            continue

        response = generate_response(user_input)

        print(f"\nEnterpriseAI: {response}\n")


if __name__ == "__main__":
    main()
