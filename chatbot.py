
import ollama
import sys

# =====================================
# CONFIGURATION
# =====================================

MODEL_NAME = "llama3.2"

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer questions in simple English.
Explain programming concepts with examples.
Be friendly and professional.
"""

# =====================================
# CHAT HISTORY
# =====================================

messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]

# =====================================
# CHECK OLLAMA CONNECTION
# =====================================

def check_ollama():

    try:
        models = ollama.list()

        installed_models = [
            model.model for model in models.models
        ]

        if not any(
            name == MODEL_NAME or name.startswith(MODEL_NAME + ":")
            for name in installed_models
        ):
            print(f"Model {MODEL_NAME} is not installed.")
            print(f"Run: ollama pull {MODEL_NAME}")
            return False

        print("Ollama connected successfully!")
        print("Model:", MODEL_NAME)
        return True

    except Exception as error:
        print("Cannot connect to Ollama.")
        print("Error:", error)
        print("Please start the Ollama application.")
        return False


# =====================================
# CHATBOT FUNCTION
# =====================================

def chatbot():

    print("\n" + "=" * 45)
    print("          PYTHON AI CHATBOT")
    print("=" * 45)

    print("Commands:")
    print("exit  - Close chatbot")
    print("clear - Clear conversation")
    print("=" * 45)

    while True:

        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                print("Please enter a message.")
                continue

            # EXIT
            if user_input.lower() == "exit":
                print("\nChatbot: Goodbye!")
                break

            # CLEAR HISTORY
            if user_input.lower() == "clear":

                messages.clear()

                messages.append({
                    "role": "system",
                    "content": SYSTEM_PROMPT
                })

                print("Chatbot: Conversation cleared!")
                continue

            # ADD USER MESSAGE
            messages.append({
                "role": "user",
                "content": user_input
            })

            print("\nChatbot is thinking...")

            # SEND TO OLLAMA
            response = ollama.chat(
                model=MODEL_NAME,
                messages=messages
            )

            # GET RESPONSE
            answer = response.message.content

            print("\nChatbot:", answer)

            # SAVE RESPONSE
            messages.append({
                "role": "assistant",
                "content": answer
            })

        except ollama.ResponseError as error:

            print("\nModel Error:", error)

            if messages and messages[-1]["role"] == "user":
                messages.pop()

        except KeyboardInterrupt:

            print("\nChatbot stopped.")
            break

        except Exception as error:

            print("\nConnection Error:", error)

            if messages and messages[-1]["role"] == "user":
                messages.pop()

            print("Check that Ollama is running.")


# =====================================
# MAIN FUNCTION
# =====================================

if __name__ == "__main__":

    if check_ollama():
        chatbot()
    else:
        sys.exit(1)
