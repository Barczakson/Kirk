import os
import json
from datetime import datetime
from typing import List, Dict, Any
from uuid import uuid4
from pydantic import BaseModel, Field, ValidationError, Literal
import time

class ReminderError(Exception):
    """Bazowy wyjątek dla przypomnień"""
    pass