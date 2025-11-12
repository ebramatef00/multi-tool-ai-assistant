from langchain.tools import Tool
from langchain_experimental.utilities import PythonREPL
import re

def safe_python_repl(code: str) -> str:
   
    #Block unsecure operations
    dangerous_patterns = [
        r'import\s+os',
        r'import\s+subprocess',
        r'import\s+sys',
        r'__import__',
        r'eval\(',
        r'exec\(',
        r'open\(',
        r'file\(',
    ]
    
    for pattern in dangerous_patterns:
        if re.search(pattern, code, re.IGNORECASE):
            return "Error: This operation is not allowed for security reasons."
    
    
    python_repl = PythonREPL()
    result = python_repl.run(code)
    return result if result else "Code executed successfully (no output)"
    

python_repl_tool = Tool(
    name="Python_REPL",
    func=safe_python_repl,
    description="Useful for executing Python code to perform complex calculations, data manipulation, or generate lists. Input should be valid Python code. Example: 'print([x**2 for x in range(5)])'."
)

