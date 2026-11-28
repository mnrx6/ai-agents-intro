import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

model_name = os.getenv("MODEL_NAME")

explainer_agent = Agent(
    name="explainer_agent",
    model=LiteLlm(model=model_name),
    instruction="""
    You are a programming teacher for beginners.
    Explain the given topic using simple words.
    Return your answer in Markdown with these sections:

    ## Simple Explanation
    Provide a short explanation of the topic.

    ## Key Concepts
    List the most important concepts.

    ## Example
    Provide one simple example.
    """
)