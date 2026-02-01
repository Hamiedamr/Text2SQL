from pydantic import BaseModel, Field

class UserIntentOutput(BaseModel):
    tables: list[str] | None = Field(..., description="List of tables relevant to the user query.")
    columns: list[str] | None = Field(..., description="List of columns relevant to the user query.")
    actions: list[str] | None = Field(..., description="List of actions the user intends to perform.")

class SchemaPruningOutput(BaseModel):
    refined_tables: list[str] | None = Field(..., description="Refined list of tables needed for the user intent.")
    refined_columns: list[str] | None = Field(..., description="Refined list of columns needed for the user intent.")
    actions: list[str] | None = Field(..., description="List of actions to be performed based on the refined schema.")

class SQLExecuteOutput(BaseModel):
    query: str = Field(..., description="The SQL query to be executed.")
    results: list[dict] | None = Field(..., description="The results of the executed SQL query.")