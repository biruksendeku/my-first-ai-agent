import argparse
import json
import re

import ollama

from tools.get_weather import get_weather
from tools.parse_action import parse_action
from run_agent import run_agent

from utils.SYSTEM_PROMPT import SYSTEM_PROMPT

MODEL = "qwen2.5:1.5b"


def main() -> None:
    parser = argparse.ArgumentParser(description="A small Ollama weather agent")
    parser.add_argument(
        "question",
        nargs="?",
        help="Question to ask (for example: What's the weather in London?)",
    )
    args = parser.parse_args()

    question = args.question
    if not question:
        try:
            question = input("Question: ").strip()
        except EOFError:
            question = ""

    if not question:
        parser.error("Please provide a question.")

    print(run_agent(question))


if __name__ == "__main__":
    main()
