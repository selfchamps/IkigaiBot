# Examples and Usage

## Using services

```python
from services.api_service import api
from services.api_helpers import get_task_by_id, set_like_dislike

# Fetch a user profile
profile = api.get('user_profile', params={'chat_id': 123})

# Get a task text
text = get_task_by_id('1', lang='ru')

# Record a like
set_like_dislike(task_id='1', param='like')
```

## Working with cache helpers

```python
from services.cache_helpers import (
    get_user_data, get_user_step, get_description_step, next_previous
)

user = get_user_data(chat_id=123)
step = get_user_step(chat_id=123)
text = get_description_step(step=step, lang='ru')
next_previous(chat_id=123, value='next')
```

## Sending keyboards

```python
from keyboards.inline_keyboards import get_like_kb, next_btn
from keyboards.reply_keyboards import get_main_menu_kb

inline = get_like_kb(task_id='5')
next_inline = next_btn(text='Далее ⏩️')
reply = get_main_menu_kb()
```

## Writing handlers

```python
from aiogram import Router, F
from aiogram.types import Message

router = Router()

@router.message(F.text == 'PING')
async def ping(message: Message):
    await message.answer('PONG')
```

## Scheduling tasks (ARQ)

```python
from services.arq_scheduler import WorkerSettings
# Configure ARQ worker with WorkerSettings in arq worker process
```
