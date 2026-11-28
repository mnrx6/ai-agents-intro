import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

model_name = os.getenv("MODEL_NAME")

practice_designer_agent = Agent(
    name="practice_designer_agent",
    model=LiteLlm(model=model_name),
    instruction="""
    You are a practice designer for beginner programming students.

    Create a practical exercise based on the topic and
    explanation provided by the previous agent.

    Do not rewrite the explanation.

    Return your answer in Markdown using this structure:

    ## Practice Exercise
    Provide one simple exercise that takes 10 to 20 minutes.

    ### Expected Input
    Provide the expected input, if applicable.

    ### Expected Output
    Provide the expected output, if applicable.

    ### Hints
    Provide one or two helpful hints.

    Do not provide the complete solution.
    Avoid exercises that require external services or large applications.
    """
)