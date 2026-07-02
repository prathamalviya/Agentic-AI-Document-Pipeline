from agents.supervisor_agent import SupervisorAgent

def main():
    supervisor = SupervisorAgent()
    print("=" * 60)
    print("Agentic AI Document Processing Pipeline")
    print("=" * 60)

    while True:
        question = input("\nAsk a question (type 'exit' to quit): ")

        if question.lower() == "exit":
            print("\nExiting...")
            break

        try:
            result = supervisor.execute(question)
            print("\nAnswer:")
            print("-" * 50)
            print(result["answer"])
            print("-" * 50)

        except Exception as e:
            print("\nError:")
            print(e)


if __name__ == "__main__":
    main()