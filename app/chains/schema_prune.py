from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from .utils import SchemaPruningOutput, UserIntentOutput

class SchemaPruningChain:
    def __init__(self, model_name: str):
        self.llm = ChatOllama(model=model_name).with_structured_output(SchemaPruningOutput)
        self.prompt = ChatPromptTemplate.from_template(
           "Given the following user intent:\n{user_intent}\n\n"
              "Refine and list the most relevant tables and columns needed to fulfill the user's intent."
        )

    def refine_columns(self, user_intent: UserIntentOutput) -> SchemaPruningOutput:
        chain = self.prompt | self.llm
        return chain.invoke({"user_intent": user_intent})