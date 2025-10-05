# Misc Utilities

## services/misc/my_callback_data.py
- class MyCallback(CallbackData, prefix='my')
- class AnswerCallback(CallbackData, prefix='answer')
- class TaskCallback(CallbackData, prefix='task')
- class TestCallback(CallbackData, prefix='test')

## services/misc/date_time.py
- check_time(chat_id: int) -> bool

## services/misc/user_current_time.py
- get_user_timezone_offset(tz: float) -> float | None
- current_time(chat_id: int, __format__: str) -> str

## services/misc/delta_weekday.py
- get_delta_weekday(weekday: int, start_point: int) -> int
- get_delta_time(__format: str = "%Y %m %d %H:%M", **kwargs)

## services/misc/pass_generator.py
- get_pass(length: int | None = 8) -> str
