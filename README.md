# AI Study Guide Generator

## Description

AI Study Guide Generator is a Python application that uses
multiple AI agents to generate study guides for programming topics.

The system receives a topic, generates an explanation, creates
a practice exercise, and reviews the content. The final study
guide is validated and saved as a Markdown file.

The project runs locally using Google ADK, LiteLLM, and Ollama.

## Requirements

- Python 3
- Google ADK
- LiteLLM
- python-dotenv
- Ollama
- Qwen3:4b local model

## Setup

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Make sure Ollama is installed and running.

Download the model if it is not already installed:

```bash
ollama pull qwen3:4b
```

Check the available models:

```bash
ollama list
```

Test the model:

```bash
ollama run qwen3:4b
```

## Configuration

Create a local environment file:

```bash
cp .env.example .env
```

The configuration file contains:

```dotenv
OLLAMA_API_BASE=http://localhost:11434
MODEL_NAME=ollama_chat/qwen3:4b
```

The project uses Ollama as its local model provider.
No API key is required for the selected local model.

The `.env` file and virtual environment are excluded
from Git using `.gitignore`.

## How to Run

Run the application from the project directory:

```bash
python main.py
```

Enter a programming topic when requested.

The application runs the three agents sequentially,
validates the generated content, and saves the result in:

```text
output/study_guide.md
```

## Example Input

```text
Python decorators
```

Other example topics:

- Python list comprehensions
- HTTP status codes
- Python generators
- Object-oriented programming

## Example Output

The following is a shortened example of the generated study guide.

```markdown
# Topic
Python decorators

## Simple Explanation
Decorators add extra behavior to functions without changing
their original code.

## Key Concepts
- First-class functions
- Wrapper functions
- Decorator syntax

## Example
A decorator can print a message before a function runs.

## Practice Exercise
Create a decorator that logs function arguments.

### Hints
- Use *args and **kwargs.
- Call the original function inside the wrapper.

## Common Mistakes
- Forgetting to call the original function.
- Not handling function arguments.

## Review Comments
Clarify how the wrapper receives arguments.

## Final Summary
Decorators help extend function behavior and support code reuse.
```

## Project Structure

```text
ai-agents-intro/
├── agents/
│   ├── explainer_agent.py
│   ├── practice_designer_agent.py
│   └── reviewer_agent.py
├── tools/
│   ├── file_writer.py
│   └── validation.py
├── output/
│   └── study_guide.md
├── data/
│   └── topic_examples.json
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

## Agents

### Explainer Agent

Receives a programming topic and generates:

- A simple explanation.
- Key concepts.
- A practical example.

### Practice Designer Agent

Receives the original topic and the explanation generated
by the Explainer Agent.

It creates a beginner-friendly exercise with expected
input, expected output, and hints when applicable.

### Reviewer Agent

Receives the draft study guide and reviews its clarity,
accuracy, and completeness.

It provides common mistakes, improvement suggestions,
review comments, and a final summary.

## Tools

### File Writer

Location: `tools/file_writer.py`

Function: `save_markdown_file()`

Saves Markdown content to a specified file path.
It creates missing directories and handles file-writing errors.

### Validation

Location: `tools/validation.py`

Function: `validate_required_sections()`

Checks whether the generated Markdown contains all eight
required sections.

It returns the validation status and a list of missing sections.

## Workflow

```mermaid
flowchart TD
    T[Topic from input] --> K[Check .env and Ollama]
    K --> E[Explainer agent]
    E --> P[Practice designer agent]
    P --> D[Draft study guide]
    D --> R[Reviewer agent]
    R --> F[Final Markdown]
    F --> V[validate_required_sections]
    V --> S[save_markdown_file]
    S --> O[(output/study_guide.md)]
    subgraph LM [Local model]
        L[LiteLLM] --> Q[Ollama running qwen3:4b]
    end
    E -.-> L
    P -.-> L
    R -.-> L
```

Google ADK manages agent execution and sessions.
LiteLLM connects the agents to Ollama, which runs
the Qwen3:4b model locally.

## Troubleshooting

| Problem | Solution |
|---|---|
| Missing environment variables | Check the `.env` file. |
| Ollama is unavailable | Make sure Ollama is running and check `OLLAMA_API_BASE`. |
| Model not found | Check the installed models using `ollama list`. |
| Empty topic | Enter a valid programming topic. |
| File-writing error | Check the file path and permissions. |
| Validation failure | Review the reported missing sections and agent instructions. |
| Slow responses | Close unnecessary applications or use a smaller model. |

## Self-Validation Checklist

- [x] Project structure created.
- [x] Local Python environment configured.
- [x] Local model tested.
- [x] Three agents implemented.
- [x] Markdown file-writing tool implemented and tested.
- [x] Validation tool implemented and tested.
- [x] Sequential workflow implemented.
- [x] Generated Markdown saved successfully.
- [x] Empty input handled.
- [x] Unavailable model handled.
- [x] Ollama connection failure handled.
- [x] File-writing errors handled.
- [x] Complete study guide passed structural validation.

## Challenges and what I learned

- **Async agents and sessions.** Google ADK runs each agent asynchronously inside a session, and passing one agent's output into the next took me a while to get right. Moving the runner and session setup into one reusable `run_agent()` function made the pipeline in `main.py` much easier to follow.
- **Agents vs. a single prompt.** A direct LLM call just returns text. Here each agent has one role and its own instructions, and the predictable steps, checking sections and writing the file, are plain Python functions that don't depend on the model.
- **Working with a small local model.** Qwen3:4b sometimes breaks the Markdown format, and once the reviewer reported a typo that wasn't in the exercise. The validator catches missing sections in code, but it can't catch wrong content, which is why accuracy is listed under the known limitations. Running three agents in a row locally is also slow.

## Known Limitations

- Generated explanations may contain inaccurate information.
- The reviewer may report incorrect or unnecessary suggestions.
- Markdown formatting may vary between executions.
- The validator checks section headings, not content accuracy.
- Validation failures are reported, but they are not
  automatically corrected.
- Review recommendations do not automatically rewrite the draft.
- Running multiple agents sequentially increases execution time.
- Performance depends on the selected model and available hardware.
- Each new execution overwrites the previous study guide.

The project was developed and tested locally on an
Apple M1 Mac with 8 GB of RAM using Qwen3:4b.
