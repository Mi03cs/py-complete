from groq import Groq

# ============================================================
# GROQ API KEY
# ============================================================
API_KEY = "api-key-hereexo"

client = Groq(api_key=API_KEY)


# ============================================================
# GET AVAILABLE MODELS
# ============================================================

def get_models():

    try:
        response = client.models.list()

        models = []

        for model in response.data:
            models.append(model.id)

        return sorted(models)

    except Exception as e:

        print("\n❌ Failed to get models")
        print("Error:", e)

        return []


# ============================================================
# SELECT MODEL
# ============================================================

def select_model():

    models = get_models()

    if not models:
        return None

    print("\n" + "=" * 65)
    print("                 AVAILABLE GROQ MODELS")
    print("=" * 65)

    for number, model in enumerate(models, start=1):
        print(f"{number:2}. {model}")

    print("=" * 65)

    while True:

        try:

            choice = int(input("\nEnter model number: "))

            if 1 <= choice <= len(models):

                selected_model = models[choice - 1]

                print("\n✓ Selected model:", selected_model)

                return selected_model

            print("❌ Invalid model number.")

        except ValueError:

            print("❌ Please enter a valid number.")


# ============================================================
# CHAT FUNCTION
# ============================================================

def chat(model):

    print("\n" + "=" * 65)
    print("                  GROQ AI CHAT")
    print("=" * 65)

    print("Model:", model)

    print("\nType your question below.")
    print("Type 'exit', 'quit' or 'bye' to stop.")
    print("=" * 65)

    # Conversation history
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant. "
                "Answer the user's questions clearly and accurately. "
                "If the user asks for an explanation, explain it simply "
                "and provide examples when useful."
            )
        }
    ]

    while True:

        try:

            # ------------------------------------------------
            # USER QUESTION
            # ------------------------------------------------

            question = input("\nYou: ").strip()

            if not question:
                continue

            # Exit commands
            if question.lower() in ["exit", "quit", "bye"]:

                print("\nAI: Goodbye! 👋")
                break

            # ------------------------------------------------
            # ADD USER QUESTION TO HISTORY
            # ------------------------------------------------

            messages.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            print("\nAI: Thinking...")

            # ------------------------------------------------
            # SEND REQUEST TO GROQ
            # ------------------------------------------------

            response = client.chat.completions.create(

                model=model,

                messages=messages,

                max_tokens=1000,

                temperature=0.7
            )

            # ------------------------------------------------
            # GET AI RESPONSE
            # ------------------------------------------------

            answer = response.choices[0].message.content

            print("\nAI:")
            print(answer)

            # ------------------------------------------------
            # SAVE AI RESPONSE TO CONVERSATION
            # ------------------------------------------------

            messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            # ------------------------------------------------
            # TOKEN USAGE
            # ------------------------------------------------

            if response.usage:

                print("\n" + "-" * 40)
                print("Token Usage")
                print("-" * 40)

                print(
                    "Prompt tokens:",
                    response.usage.prompt_tokens
                )

                print(
                    "Completion tokens:",
                    response.usage.completion_tokens
                )

                print(
                    "Total tokens:",
                    response.usage.total_tokens
                )

        except Exception as e:

            print("\n❌ API ERROR:")
            print(e)

            # Remove the last user message if API failed
            if messages and messages[-1]["role"] == "user":
                messages.pop()


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    print("\n" + "=" * 65)
    print("                 GROQ AI ASSISTANT")
    print("=" * 65)

    # Select model
    model = select_model()

    # Start chat
    if model:

        print("\n✓ API connection ready.")

        chat(model)

    else:

        print("\n❌ No model available.")