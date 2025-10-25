# terminalbot/chat_client.py

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

def main():
    """
    A simple terminal chatbot using ChatterBot.
    The bot learns from English corpus data and can interact with the user via console.
    """

    print("Initializing chatbot...")

    # Create chatbot instance
    chatbot = ChatBot(
        'TerminalBot',
        storage_adapter='chatterbot.storage.SQLStorageAdapter',
        database_uri='sqlite:///chatbot_database.sqlite3'
    )

    # Train the chatbot using the English corpus
    trainer = ChatterBotCorpusTrainer(chatbot)
    trainer.train('chatterbot.corpus.english')

    print("\n🤖 TerminalBot is ready to chat! (type 'exit' to quit)\n")

    # Start chat loop
    while True:
        try:
            user_input = input("You: ")

            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("Bot: Goodbye! Have a great day! 👋")
                break

            bot_response = chatbot.get_response(user_input)
            print(f"Bot: {bot_response}")

        except (KeyboardInterrupt, EOFError, SystemExit):
            print("\nBot: Exiting chat. Bye!")
            break


if __name__ == "__main__":
    main()
