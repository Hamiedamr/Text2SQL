"""
Target module to extract user intent from user query using refernce info about the database.
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from .utils import UserIntentOutput
"""
Takes user query and reference database info to extract user intent
"""

class UserIntentChain:
    def __init__(self, model_name: str):
        self.llm = ChatOllama(model=model_name).with_structured_output(UserIntentOutput)
        self.prompt = ChatPromptTemplate.from_template(
            "Given the following database information:\n"
            "{db_info}\n\n"
            "And the user query:\n"
            "{user_query}\n\n"
            "Extract and describe the user's intent in detail."
        )

    def extract_intent(self, user_query: str) -> str:
        chain = self.prompt | self.llm
        return chain.invoke({"db_info": self.__get_db_info(), "user_query": user_query})
    
    def __get_db_info(self) -> str:
        # Placeholder method to get database info
        with open("app/chains/test_metadata.txt", "r") as file:
            return file.read()

