from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()


def ask_llm(messages):

    return (
        client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )
    )