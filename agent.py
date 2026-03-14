import os
import getpass
from langchain_anthropic import ChatAnthropic
from tools import tools_list
from pydantic_models import TicketAnalysis

def _set_env(var: str):
    if not os.environ.get(var):
        os.environ[var] = getpass.getpass(f"{var}: ")

_set_env("ANTHROPIC_API_KEY")

llm = ChatAnthropic(model="claude-sonnet-4-6")

structured_llm = llm.with_structured_output(TicketAnalysis)

"""--------Застосування---------"""
#output = structured_llm.invoke("How does Calcium CT score relate to high cholesterol?")
"""--------Застосування---------"""


# llm_with_tools = llm.bind_tools(tools_list) не запускати!