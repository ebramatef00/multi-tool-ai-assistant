import streamlit as st
from agent import MultiToolAgent
import os
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(
    page_title="Multi-Tool AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .tool-badge {
        background-color: #E3F2FD;
        padding: 0.25rem 0.75rem;
        border-radius: 1rem;
        font-size: 0.85rem;
        color: #1976D2;
        display: inline-block;
        margin: 0.25rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = None

if "show_reasoning" not in st.session_state:
    st.session_state.show_reasoning = False

# Header
st.markdown('<div class="main-header">🤖 Multi-Tool AI Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Powered by LangChain & Google Gemini</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # API Key input (optional - can use .env)
    api_key = st.text_input(
        "Google API Key (optional)",
        type="password",
        value=os.getenv("GOOGLE_API_KEY", ""),
        help="Enter your Google Gemini API key or set it in .env file"
    )
    
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
    
    st.divider()
    
    # Tool selection
    st.subheader("🛠️ Available Tools")
    
    tool_options = {
        "Calculator": "Perform mathematical calculations",
        "Python_REPL": "Execute Python code",
        "Current_Time": "Get current date and time",
        "Joke_Generator": "Generate random jokes"
    }
    
    enabled_tools = []
    for tool_name, description in tool_options.items():
        if st.checkbox(tool_name, value=True, help=description):
            enabled_tools.append(tool_name)
    
    st.divider()
    
    # Show reasoning toggle
    st.session_state.show_reasoning = st.checkbox(
        "Show Agent Reasoning",
        value=False,
        help="Display the agent's thought process"
    )
    
    st.divider()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.session_state.agent = None
        st.rerun()
    
    st.divider()
    
    # Info section
    st.subheader("ℹ️ About")
    st.markdown("""
    This AI assistant can:
    - Solve math problems
    - Execute Python code
    - Tell you the time
    - Share programming jokes
    
    **Try asking:**
    - "What's 234 * 567?"
    - "Generate 5 random numbers and calculate their average"
    - "What time is it?"
    - "Tell me a joke!"
    """)

# Initialize or update agent
if st.session_state.agent is None or st.session_state.get("last_tools") != enabled_tools:
    try:
        st.session_state.agent = MultiToolAgent(enabled_tools=enabled_tools)
        st.session_state.last_tools = enabled_tools
    except Exception as e:
        st.error(f"Error initializing agent: {str(e)}")
        st.stop()

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # Show reasoning if available and enabled
        if st.session_state.show_reasoning and "reasoning" in message and message["reasoning"]:
            with st.expander("🧠 Agent Reasoning"):
                for step in message["reasoning"]:
                    st.text(step)

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = st.session_state.agent.run(prompt)
                response = result["output"]
                
                # Extract reasoning steps
                reasoning_steps = []
                if result["intermediate_steps"]:
                    for action, observation in result["intermediate_steps"]:
                        reasoning_steps.append(f"Action: {action.tool}")
                        reasoning_steps.append(f"Input: {action.tool_input}")
                        reasoning_steps.append(f"Output: {observation}")
                        reasoning_steps.append("---")
                
                st.markdown(response)
                
                # Show reasoning if enabled
                if st.session_state.show_reasoning and reasoning_steps:
                    with st.expander("🧠 Agent Reasoning"):
                        for step in reasoning_steps:
                            st.text(step)
                
                # Add assistant message with reasoning
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "reasoning": reasoning_steps
                })
                
            except Exception as e:
                error_msg = f"An error occurred: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                    "reasoning": []
                })

# Footer
st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    st.caption("💡 Tip: Enable 'Show Agent Reasoning' to see how the AI thinks")
with col2:
    st.caption(f"🛠️ Active Tools: {len(enabled_tools)}")
with col3:
    st.caption(f"💬 Messages: {len(st.session_state.messages)}")