from completion import get_completion_chat, get_response_deepseek


def main():
    print("🤖 Chat iniciado. Digite 'sair' para encerrar.\n")
    counter = 0

    while True:
        if counter == 0:
            user_input = input("🤖 Como posso te ajudar? ")
        else:
            user_input = input("🤖 Te ajudo em algo mais? ")

        counter += 1

        if user_input.lower() in ["sair", "exit", "quit"]:
            print("🤖 Encerrando chat. Muito obrigado!")
            break

        reply = get_completion_chat(user_input)

        print(f"🤖 IA: {reply}\n")


if __name__ == "__main__":
    main()
