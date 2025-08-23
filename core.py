import os
from datetime import datetime
from typing import Any, Dict
from uuid import uuid4
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.mcp import MCPServerStreamableHTTP
import logfire
from tools import(
    create_task, list_tasks, delete_task, update_task, get_task, TaskManager
)
from tools import (
    write_note, list_notes, search_notes, read_note, NoteManager
)
# server = MCPServerStreamableHTTP('http://localhost:8000/mcp')  # Commented out for now  
from dotenv import load_dotenv
load_dotenv()
KEY = os.getenv('OPENROUTER_API_KEY')
logfire_token=os.getenv('LOGFIRE_TOKEN')

#import NoteManager from tools/notes.py testing by print(note_manager)

print("NoteManager instance:", NoteManager())

# configure logfire
logfire.configure(token=logfire_token)
logfire.instrument_pydantic_ai()
model = OpenAIModel(
    'z-ai/glm-4.5-air:free',
    provider=OpenAIProvider(
        base_url='https://openrouter.ai/api/v1', api_key=KEY
    ),
)
Kirk = Agent(model)
#import NoteManager from tools/notes.py testing by print(note_manager)

print("NoteManager instance:", NoteManager())


#NoteManager tools
note_manager = NoteManager()
Kirk.tool_plain(note_manager.write_note)
Kirk.tool_plain(note_manager.list_notes)
Kirk.tool_plain(note_manager.search_notes)
Kirk.tool_plain(note_manager.read_note)

#task_manager tools
task_manager = TaskManager()
Kirk.tool_plain(task_manager.create_task)
Kirk.tool_plain(task_manager.list_tasks)    
Kirk.tool_plain(task_manager.delete_task)
Kirk.tool_plain(task_manager.update_task)
Kirk.tool_plain(task_manager.get_task)


@Kirk.tool_plain
def get_current_time() -> datetime:
    """Used to get the current time."""
    return datetime.now()


        
Kirk.to_cli_sync()