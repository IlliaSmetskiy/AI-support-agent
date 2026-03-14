from agent import structured_llm
from prompts import ANALYZE_PROMPT

def analyze(chat):
    dialog = chat["turns"]
    dialog_for_llm = ""
    for d in dialog:
        dialog_for_llm = dialog_for_llm + f"role: {d["role"]}, message: {d["message"]}\n"
    output = structured_llm.invoke(ANALYZE_PROMPT)