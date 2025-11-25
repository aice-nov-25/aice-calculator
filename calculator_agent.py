"""
Calculator agent that uses tools to solve math problems
"""

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, ToolMessage
from calculator_tools import CALCULATOR_TOOLS

load_dotenv()


def create_calculator_agent():
    """Create an LLM that can use calculator tools"""

    # TODO: Initialize the LLM with ChatGoogleGenerativeAI
    # Use model "gemini-2.5-flash-preview-04-17" and temperature 0

    # TODO: Bind the tools to the LLM using bind_tools()

    pass  # Remove this line when you implement the function


def solve_math_problem(problem: str):
    """Solve a math problem using the calculator agent"""

    print(f"Problem: {problem}")
    print("-" * 50)

    # TODO: Create the agent by calling create_calculator_agent()

    # TODO: Create a prompt that encourages the AI to use tools

    # TODO: Send the prompt to the agent and get a response

    # TODO: Check if the response contains tool calls

    # TODO: If there are tool calls, execute them and send results back

    # TODO: Continue until no more tool calls are needed

    print("Not implemented yet!")
    return None
