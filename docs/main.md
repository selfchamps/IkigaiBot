# Application Entry

## main.py
- start_bot() -> None

Flow:
- Includes routers from handlers
- Initializes cache with bot data from API
- Sets bot commands
- Creates Redis pool
- Starts polling and startup notifications

Example:
```python
import asyncio
from main import start_bot

asyncio.run(start_bot())
```
