
from .chains.user_intent import UserIntentChain
def main():
    user_query = input("Enter your query: ")
    user_intent_chain = UserIntentChain(model_name='qwen3:4b-instruct')
    intent = user_intent_chain.extract_intent(user_query)
    print("Extracted User Intent:")
    print(intent)
if __name__ == "__main__":
    main()
