
from .chains.user_intent import UserIntentChain
from .chains.schema_prune import SchemaPruningChain
from .chains.sql_execute import SQLExecuteChain
from langchain.agents import create_agent
from langchain_core.tools import StructuredTool
from langchain_ollama import ChatOllama
from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_core.messages import SystemMessage, HumanMessage, AIMessageChunk, ToolCallChunk, AIMessage
from langchain_core.prompts import ChatPromptTemplate
import sqlite3

conn = sqlite3.connect('checkpoints.sqlite', check_same_thread=False)
memory = SqliteSaver(conn)
memory.setup()

def main():
    user_intent_chain = UserIntentChain(model_name='qwen2.5')
    refinement_chain = SchemaPruningChain(model_name='qwen2.5')
    
    user_intent_chain_tool = StructuredTool.from_function(
        func=user_intent_chain.extract_intent,
        name="User Intent Extraction Tool",
        description="Extracts user intent from a query using database reference information."
    )
    schema_pruning_chain_tool = StructuredTool.from_function(
        func=refinement_chain.refine_columns,
        name="Schema Pruning Tool",
        description="Refines and lists the most relevant tables and columns needed to fulfill the user's intent."
    )

    sqlexecute_chain = SQLExecuteChain(query_db_path='./company.db')
    sql_execute_tool = StructuredTool.from_function(
        func=sqlexecute_chain.execute_query,
        name="SQL Execute Tool",
        description="Executes the provided SQL query and returns the results."
    )

    agent = create_agent(
        tools=[user_intent_chain_tool, schema_pruning_chain_tool, sql_execute_tool],
        model=ChatOllama(model='qwen2.5', temperature=0.0),
        checkpointer=memory,
        system_prompt="""You are DBA expert
---
Use only the provided tools to answer user queries."""
    )
      

    while user_query := input("\nEnter your query: "):
        if user_query.lower() in {'exit', 'quit'}:
            break
        chunks = agent.stream({'messages': [HumanMessage(content=user_query)]},
                              stream_mode='messages',
                              config={'configurable': {'thread_id':'1', "checkpoint_ns": ""}})
        for chunk, metadata in chunks:
            if metadata['langgraph_node'] == 'tools':
                # print(chunk.content, end='', flush=True)
                pass
            elif metadata['langgraph_node'] == 'model':
                print(chunk.content, end='', flush=True)
                
        
if __name__ == "__main__":
    main()
