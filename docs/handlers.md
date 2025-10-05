# Handlers API

All handlers expose a `router: Router` and decorated coroutine handlers.

## handlers/users/start_handler.py
- command_start_handler(message: Message) -> None
- join_request_handler(message: Message)

## handlers/users/user_handler.py
- command_start_handler(message: Message) -> None
- cancel_btn(callback: CallbackQuery)
- next_btn(callback: CallbackQuery)

## handlers/users/support_handler.py
- send_message_to_admin(msg_id: uuid.UUID, user_chat_id: int, msg_type: str, msg_text: str) -> None
- update_user_data(chat_id: int, data_key: str, msg_text: str) -> None
- send_exception_msg(user_chat_id: int, admin_chat_id: int, exception: Exception) -> None
- trouble_send(message: Message, state: FSMContext) -> None
- idea_send(message: Message, state: FSMContext) -> None

## handlers/users/menu_handler.py
- main_menu(message: Message)
- get_count_life(message: Message)
- get_menu_info(message: Message)
- get_menu_settings(message: Message)
- get_menu_support(message: Message)
- get_main_menu(message: Message)
- get_login_and_pass(message: Message)
- get_account(message: Message)
- get_life_wheel(message: Message)
- trouble(message: Message, state: FSMContext)
- idea(message: Message, state: FSMContext)
- handler_cancel(message: Message, state: FSMContext, text: str, **kwargs) -> None

## handlers/users/geo_handler.py
- update_user_timezone(chat_id: int, timezone_offset: str) -> None
- send_timezone_message(message: Message, timezone_name: str, timezone_offset: str) -> None
- location_handler(message: Message)

## handlers/users/answer_handler.py
- answer(message: Message)
- answer_again(message: Message)
- answer_edit_again(message: Message)
- write_answer(callback: CallbackQuery, state: FSMContext)
- audio_msg(message: Message)
- ok(message: Message, state: FSMContext, arqredis: ArqRedis) -> None
- my_answers(message: Message)

## handlers/users/registration_handler.py
- reg_handler(callback: CallbackQuery) -> None

## handlers/users/like_handler.py
- reaction_handler(callback: CallbackQuery, callback_data: MyCallback)

## handlers/users/pay_handler.py
- all_messages(message: Message)
- pre_checkout_process(pre_checkout: PreCheckoutQuery)
- successful_pyment(message: Message)

## handlers/users/answer_edit_handler.py
- answer_edit_handler(message: Message, arqredis: ArqRedis)
- answer_re_edit_handler(message: Message, arqredis: ArqRedis)
- view(callback: CallbackQuery, callback_data: TaskCallback)
- collapse(callback: CallbackQuery, callback_data: TaskCallback)
- edit(callback: CallbackQuery, state: FSMContext, callback_data: MyCallback)
- change(message: Message, state: FSMContext, arqredis: ArqRedis)

## handlers/users/next_handler.py
- next_button_handler(callback: types.CallbackQuery)

## handlers/users/contact_handler.py
- contact_handler(message: Message)

## handlers/questions.py
- answer_yes(callback: CallbackQuery)
- answer_no(callback: CallbackQuery)

## handlers/admin/list_user_handler.py
- get_list_users_cache(message: Message)

## handlers/admin/send_task.py
- start_send_task(message: types.Message, state: FSMContext)
- process_chat_id(message: types.Message, state: FSMContext)
- process_task_id(message: types.Message, state: FSMContext, arqredis: ArqRedis)

## handlers/admin/user_data_handler.py
- get_user_data(message: Message) -> None
- job_that_executes_once(message: Message)
- get_user_data(message: Message, state: FSMContext)
- number_entered(message: Message, state: FSMContext)
