from langchain.tools import Tool
import numexpr as ne

def calculator(expression: str) -> str:
    
    try:
        # Evaluate the mathematical expression by numexpr which is faster than numpy
        result = ne.evaluate(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"


calculator_tool = Tool(
    name="Calculator",
    func=calculator,
    description="Useful for performing mathematical calculations. Input should be expression like '2+2' or 'sqrt(16)' or '10*5+3'."
)

