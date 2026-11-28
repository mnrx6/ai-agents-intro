import asyncio
import os
import json

from urllib.request import urlopen
from urllib.error import URLError
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from tools.file_writer import save_markdown_file
from tools.validation import validate_required_sections


load_dotenv()


def check_configuration():
    model_name = os.getenv("MODEL_NAME")
    api_base = os.getenv("OLLAMA_API_BASE")

    if not model_name or not api_base:
        raise ValueError(
            "Missing MODEL_NAME or OLLAMA_API_BASE in .env"
        )

    if not model_name.startswith("ollama_chat/"):
        raise ValueError("MODEL_NAME must start with ollama_chat/")

    local_model = model_name.split("/", 1)[1]

    try:
        with urlopen(
            f"{api_base.rstrip('/')}/api/tags",
            timeout=5
        ) as response:
            data = json.load(response)

    except (URLError, TimeoutError) as e:
        raise ConnectionError(
            "Cannot connect to Ollama. Make sure it is running."
        ) from e

    available_models = [
        model["name"] for model in data["models"]
    ]

    if local_model not in available_models:
        raise ValueError(
            f"Model not found. Run: ollama pull {local_model}"
        )


async def run_agent(agent, prompt):

    session_service = InMemorySessionService()

    runner = Runner(
        agent=agent,
        app_name="study_guide",
        session_service=session_service
    )

    session = await session_service.create_session(
        app_name="study_guide",
        user_id="user_1",
        session_id="session_1"
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text=prompt)]
    )

    final_response = ""

    async for event in runner.run_async(
        user_id="user_1",
        session_id=session.id,
        new_message=message
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text and not part.thought:
                        final_response += part.text + "\n"

    if not final_response.strip():
        raise RuntimeError(
            f"{agent.name} returned an empty response."
        )

    return final_response


def assemble_draft(topic, explanation, practice):
    return (
        f"# Topic\n{topic}\n\n"
        f"{explanation}\n\n"
        f"{practice}"
    )


def assemble_final_markdown(draft, review):
    return f"{draft}\n\n{review}"


async def main():

    topic = input("Enter a programming topic: ").strip()

    if not topic:
        print("Error: Topic cannot be empty.")
        return

    try:
        check_configuration()
    except (ValueError, ConnectionError) as e:
        print(f"Configuration error: {e}")
        return

    from agents.explainer_agent import explainer_agent
    from agents.practice_designer_agent import practice_designer_agent
    from agents.reviewer_agent import reviewer_agent

    # Step 1: Generate explanation
    print("Generating explanation...")

    explanation = await run_agent(
        explainer_agent,
        topic
    )

    # Step 2: Generate practice exercise
    print("Generating practice exercise...")

    practice_prompt = f"""
    Topic: {topic}

    Explanation:
    {explanation}
    """

    practice = await run_agent(
        practice_designer_agent,
        practice_prompt
    )

    # Step 3: Assemble draft
    draft = assemble_draft(
        topic,
        explanation,
        practice
    )

    # Step 4: Review draft
    print("Reviewing study guide...")

    review = await run_agent(
        reviewer_agent,
        draft
    )

    # Step 5: Assemble final guide
    final_markdown = assemble_final_markdown(
        draft,
        review
    )

    print("\n" + final_markdown)

    # Step 6: Validate guide
    print("Validating study guide...")

    validation_result = validate_required_sections(
        final_markdown
    )

    if validation_result["valid"]:
        print("Validation passed.")
    else:
        print("Validation failed.")
        print("Missing sections:")

        for section in validation_result["missing_sections"]:
            print(f"- {section}")

    # Step 7: Save guide
    result = save_markdown_file(
        "output/study_guide.md",
        final_markdown
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())