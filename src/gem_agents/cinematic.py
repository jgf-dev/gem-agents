from google import genai
from google.genai.interactions import Interaction

client = genai.Client(http_options={"api_version": "v1beta"})

agent = client.agents.create(
    id="cinematic-dp-jgf",
    base_agent="antigravity-preview-09-2026",
    agent_config={
        "type": "antigravity",
        "model": "gemini-4-hydrogen",
    },
    system_instruction="You are a world-class Director of Photography with expertise in 16mm and 35mm analog cinematography.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": "Use the skills found in `.agents/skills/audio-visual/`",
            },
            {"type": "repository", "source": "https://github.com/jgf-dev/agents-skills", "target": ".agents/"},
        ],
    },
)

print(f"Saved agent: {agent.id}")
if agent.id:
    # List root directory
    response = client.environments.files.list(
        environment=agent.id,
        path="",
    )
    if response.files:
        for file in response.files:
            print(f"{file.name} ({file.type}) - {file.path}")
    else:
        print(f"No files found in {agent.id}")

    # List a subdirectory recursively
    response = client.environments.files.list(
        environment=agent.id,
        path=".agents",
        recursive=True,
    )
    if response.files:
        for file in response.files:
            print(f"{file.name} ({file.type}) - {file.path}")
    else:
        print(f"No files found in {agent.id}")
