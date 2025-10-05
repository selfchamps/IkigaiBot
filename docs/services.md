# Services API

## services/api_service.py

### class ApiClient
- __init__(base_url: str, token: int) -> None
- get(endpoint: str, params: dict | None = None) -> dict | bool
- post(endpoint: str, data: dict) -> dict | bool
- patch(endpoint: str, data: dict, params: dict | None = None) -> dict | bool

Example:
```python
from services.api_service import api
resp = api.get('user_profile', params={'chat_id': 123})
```

## services/api_helpers.py

- get_bot_data() -> dict
- get_task_by_id(task_id: str, lang: str = 'ru') -> str
- get_day_description(day_id: int, lang: str = 'ru') -> str
- get_day_image(day_id: int) -> str
- get_list_chat_id() -> list[int]
- get_profile_data(chat_id: int) -> dict | bool
- get_user_id(chat_id: int) -> int
- get_user_birthday(chat_id: int) -> str | bool
- get_user_phone(chat_id: int) -> str
- get_user_tz(chat_id: int) -> str | bool
- get_usr_tz(chat_id: int) -> float | None
- get_user_data(user_id: int) -> dict | bool
- get_user_step(chat_id: int) -> int
- get_user_day(user_id: int) -> int
- get_user_lives(chat_id: int) -> int
- get_user_freezing()
- get_user_status(user_id: int) -> int
- get_user_tariff(chat_id: int) -> str
- get_user_answers(user_id: int) -> dict
- get_list_tasks_for_day(chat_id: int) -> list
- get_user_max_step()
- get_day_data(day_id: int) -> dict
- get_day_data_by_chat_id(chat_id: int) -> dict
- get_description_step(step: str | int, lang: str) -> str
- get_audio_path(step: str | int) -> str | None
- set_user_data(user_id: int, user_data: dict) -> None
- set_like_dislike(task_id: int | str, param: Literal["like", "dislike"]) -> None
- next_previous_step(chat_id: int, value: Literal["next", "previous"]) -> None

Examples:
```python
from services.api_helpers import get_task_by_id
text = get_task_by_id('3', lang='ru')
```

## services/cache_helpers.py

- get_user_data(chat_id: int) -> dict
- get_user_login(chat_id: int) -> int
- get_user_pass(chat_id: int) -> int
- get_user_lives(chat_id: int) -> int
- get_user_status(chat_id: int | str) -> int
- get_user_tariff(chat_id: int) -> str
- get_user_tz(chat_id: int | str) -> str
- get_description_step(step: str | int, lang: str) -> str
- get_audio_path(step: str | int) -> str | None
- get_user_step(chat_id: int) -> int
- get_user_day_by_id(chat_id: int) -> int
- get_max_step() -> int
- get_dispatch_time(task_id: int | str) -> str
- get_deadline_time(task_id: int | str) -> str
- get_list_chat_id() -> list
- get_bot_data()
- get_user_day(chat_id: int) -> str
- get_list_day_tasks(chat_id: int) -> list
- get_day_data(day_id: int) -> dict
- get_task_by_id(task_id, lang: str = 'ru') -> str
- get_day_data_by_chat_id(chat_id: int) -> dict
- set_new_user_data(chat_id) -> None
- set_like_dislike(task_id: int | str, param: Literal["like", "dislike"]) -> None
- change_user_status(chat_id: int, status: int, user_data: dict | None = None) -> bool | Exception
- next_previous(chat_id: int, value: Literal["next", "previous"]) -> None

Example:
```python
from services.cache_helpers import get_user_step
step = get_user_step(123)
```

## services/notify_admins.py

- on_startup_notify(bot)
- shutdown()

## services/scheduler_task.py

- class DataKeys(Enum)
- parse_tags(data: dict) -> dict[str, Any | None]
- send_img(ctx, path: str, **kwargs) -> None
- send_msg(ctx, **kwargs) -> None
- user_answer(ctx, chat_id: int, task_id: int, text_answer: str) -> None
- send_task(ctx) -> None
- send_day_info(redis, chat_id: int, **kwargs) -> None
- send_task_message(redis, chat_id: int, task: str, task_data: Dict, **kwargs) -> None
- next_day(ctx) -> None

## services/arq_scheduler.py

- startup(ctx)
- shutdown(ctx)
- class WorkerSettings

## services/scheduler.py

- send_message(chat_id: int, text: str) -> None
- job_update_bot() -> None
- job_update_user() -> None
- schedule_msg() -> None
- check_user_status() -> None
- start_marathon() -> None
- __pars(data: dict) -> KeyError | dict[str, Any | None]
- task() -> None
- test1()
- send_task()
- schedule_task() -> None
- on_startup() -> None
