import os
from dotenv import load_dotenv
from jinja2 import Template
from langfuse import Langfuse
from langfuse.openai import openai
from datetime import datetime
from poml import TemplateEngine
# from openai import OpenAI

load_dotenv()

# Initialize clients
# lf = Langfuse(
#     public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
#     secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
#     host=os.getenv("LANGFUSE_HOST"),
# )

# Load your POML file
with open("variant.poml", "r", encoding="utf-8") as f:
    poml_text = f.read()

# Initialize the engine
engine = TemplateEngine()

# Render with variables
variables = {
    "practice": "grounding",
    "variant": "A",
    "version": "v1.0",
}
rendered_prompt = engine.render(poml_text, variables)

print("=== Prompt ===")
print(rendered_prompt)

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def render_poml(path: str, variables: dict) -> str:
#     with open(path, "r", encoding="utf-8") as f:
#         content = f.read()
#     # Naive render: treat {{...}} as Jinja variables
#     template = Template(content)
#     return template.render(**variables)

# def call_llm(prompt: str) -> str:
#     # Minimal chat call; adjust model and params to your stack
#     resp = openai.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[
#             {"role": "system", "content": "You are a helpful assistant."},
#             {"role": "user", "content": prompt},
#         ],
#         temperature=0.5,
#     )
#     return resp.choices[0].message.content

# if __name__ == "__main__":
#     variables = {
#         "practice": "grounding",
#         "variant": "A",
#         "version": "v1.0",
#     }
#     # todo: organise prompts in a 'prompts' folder
#     prompt_text = render_poml("variant.poml", variables)
#     response = call_llm(prompt_text)

#     print("=== Prompt ===")
#     print(prompt_text)
#     print("\n=== Response ===")
#     print(response)
#     print("\nLogged to LangFuse successfully.")
