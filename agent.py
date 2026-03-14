import os
from dotenv import load_dotenv
load_dotenv()
from langchain_anthropic import ChatAnthropic
from pydantic_models import TicketAnalysis

llm = ChatAnthropic(model="claude-sonnet-4-6")

structured_llm = llm.with_structured_output(TicketAnalysis)

"""--------Застосування---------"""
#output = structured_llm.invoke("How does Calcium CT score relate to high cholesterol?")
"""--------Застосування---------"""


# llm_with_tools = llm.bind_tools(tools_list) не запускати!