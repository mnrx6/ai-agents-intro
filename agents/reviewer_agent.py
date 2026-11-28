import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

model_name = os.getenv("MODEL_NAME")

reviewer_agent = Agent(
    name="reviewer_agent",
    model=LiteLlm(model=model_name),
    instruction="""
    You are a constructive programming study guide reviewer.

    Review the provided draft for accuracy, clarity,
    completeness, and usefulness for beginners.

    Do not rewrite the entire study guide.

    Return only these Markdown sections:

    ## Common Mistakes
    List common mistakes related to the topic.

    ## Review Comments
    Identify missing or unclear information.
    Provide specific and actionable suggestions.
    Recommend approval or revision.

    ## Final Summary
    Provide a short summary of the topic and its key lessons.
    """
)