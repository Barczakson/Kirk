import os
from datetime import datetime
from typing import Any, Dict
from uuid import uuid4
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.mcp import MCPServerStreamableHTTP
import logfire
from tools import (
    create_task, list_tasks, delete_task, update_task, get_task,
    write_note, list_notes, search_notes, read_note,
    create_reminder, list_reminders, get_reminder, delete_reminder
)
# server = MCPServerStreamableHTTP('http://localhost:8000/mcp')  # Commented out for now  
from dotenv import load_dotenv
load_dotenv()
KEY = os.getenv('OPENROUTER_API_KEY')
logfire_token=os.getenv('LOGFIRE_TOKEN')


# configure logfire with proper settings
logfire.configure(
    token=logfire_token,
    send_to_logfire=True,
    console=False
)
logfire.instrument_pydantic_ai()

# Additional instrumentation would require extra packages
# logfire.instrument_requests()  # requires opentelemetry-instrumentation-requests
# logfire.instrument_httpx()     # requires opentelemetry-instrumentation-httpx
model = OpenAIModel(
    'meta-llama/llama-3.1-70b-instruct',
    provider=OpenAIProvider(
        base_url='https://openrouter.ai/api/v1',
        api_key=KEY
    )
)

with logfire.span("agent_initialization") as span:
    Kirk = Agent(model)
    span.set_attribute("model_name", "meta-llama/llama-3.1-70b-instruct")
    span.set_attribute("provider", "openrouter")

# Register all tools
Kirk.tool_plain(create_task)
Kirk.tool_plain(list_tasks)
Kirk.tool_plain(delete_task)
Kirk.tool_plain(update_task)
Kirk.tool_plain(get_task)

Kirk.tool_plain(write_note)
Kirk.tool_plain(list_notes)
Kirk.tool_plain(search_notes)
Kirk.tool_plain(read_note)

Kirk.tool_plain(create_reminder)
Kirk.tool_plain(list_reminders)
Kirk.tool_plain(get_reminder)
Kirk.tool_plain(delete_reminder)   


@Kirk.tool_plain
def get_current_time() -> datetime:
    """Used to get the current time."""
    with logfire.span("get_current_time") as span:
        current_time = datetime.now()
        span.set_attribute("timestamp", current_time.isoformat())
        return current_time


        
Kirk.to_cli_sync()