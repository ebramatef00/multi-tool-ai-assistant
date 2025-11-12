from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from tools import calculator_tool, python_repl_tool, time_tool, joke_tool
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class MultiToolAgent:
    
    def __init__(self, enabled_tools=None):
    
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=0.7
        )
        
        self.all_tools = {
            "Calculator": calculator_tool,
            "Python_REPL": python_repl_tool,
            "Current_Time": time_tool,
            "Joke_Generator": joke_tool
        }
        
        if enabled_tools is None:
            self.tools = list(self.all_tools.values())
        else:
            self.tools = [self.all_tools[tool] for tool in enabled_tools if tool in self.all_tools]
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        self.agent = self._create_agent()
    
    def _create_agent(self):
        template = """You are a helpful AI assistant with access to various tools.

    You have access to the following tools:

    {tools}

        Use the following format:

        Question: the input question you must answer
        Thought: you should always think about what to do
        Action: the action to take, should be one of [{tool_names}]
        Action Input: the input to the action
        Observation: the result of the action
        ... (this Thought/Action/Action Input/Observation can repeat N times)
        Thought: I now know the final answer
        Final Answer: the final answer to the original input question

        Important guidelines:
        - Always use tools when they can help answer the question
        - For math problems, use the Calculator or Python_REPL
        - For time-related questions, use Current_Time
        - If asked for a joke, use Joke_Generator
        - Think step by step
        - Be conversational and friendly in your final answer

        Begin!

        Question: {input}
        Thought: {agent_scratchpad}"""
        
        prompt = PromptTemplate.from_template(template)
        
        
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create agent executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=5,
            memory=self.memory
        )
        
        return agent_executor
    
    def run(self, query: str) -> dict:
        try:
            result = self.agent.invoke({"input": query})
            return {
                "output": result.get("output", "I couldn't process that request."),
                "intermediate_steps": result.get("intermediate_steps", [])
            }
        except Exception as e:
            return {
                "output": f"An error occurred: {str(e)}",
                "intermediate_steps": []
            }
    
    def update_tools(self, enabled_tools):
        self.tools = [self.all_tools[tool] for tool in enabled_tools if tool in self.all_tools]
        self.agent = self._create_agent()

