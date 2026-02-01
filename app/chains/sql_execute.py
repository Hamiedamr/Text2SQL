from .utils import SQLExecuteOutput
from sqlite3 import connect

class SQLExecuteChain:
    def __init__(self, query_db_path: str):
        self.conn = connect(query_db_path, check_same_thread=False)
        
    def execute_query(self, sql_query: str) -> SQLExecuteOutput:
        self.conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.description)}
        cursor = self.conn.cursor()
        cursor.execute(sql_query)
        results = cursor.fetchall()
        return SQLExecuteOutput(query=sql_query, results=results)