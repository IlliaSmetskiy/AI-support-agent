from agent import structured_llm
from prompt import ANALYZE_SYSTEM_PROMPT, ANALYZE_USER_PROMPT, chat_dict_to_str
from langchain_core.messages import SystemMessage, HumanMessage
import json
import os
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)

def analyze(chat, output_path: str = "analysis.json"):
    chat_id = chat.get("conversation_id")
    logging.info(f"Starting analysis for chat_id={chat_id}")

    ticket_text = chat_dict_to_str(chat)
    user_prompt = ANALYZE_USER_PROMPT + "\n" + ticket_text
    logging.info(f"{datetime.now()} Sending request to LLM...")

    output = structured_llm.invoke([
        SystemMessage(content=ANALYZE_SYSTEM_PROMPT),
        HumanMessage(content=user_prompt),
    ])

    logging.info(f"{datetime.now()} LLM response received")

    result = {
        "chat_id": chat_id,
        **output.model_dump()
    }

    logging.info(f"Analysis result: {result}")

    if os.path.exists(output_path):
        logging.info(f"Output file '{output_path}' exists. Reading existing data.")
        with open(output_path, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                logging.warning("JSON file was empty or corrupted. Starting new list.")
                data = []
    else:
        logging.info(f"Output file '{output_path}' not found. Creating new one.")
        data = []

    data.append(result)

    logging.info("Writing updated results to file")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    logging.info(f"Analysis for chat_id={chat_id} saved successfully")

    return result

if __name__ == "__main__":
    print("Script started")

    with open("data.json", "r", encoding="utf-8") as f:
        chats = json.load(f)

    print(f"Loaded {len(chats)} chats")

    for chat in chats:
        analyze(chat)

