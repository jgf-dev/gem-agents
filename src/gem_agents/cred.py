import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(http_options={"api_version": "v1beta"})

credential = client.credentials.create(
    id="github-production",
    type="bearer_token",
    token=os.getenv("GH_TOKEN"),
)

print(f"Credential ID: {credential.id}, Status: {credential.status}")
