# Keyboards API

## keyboards/inline_keyboards.py
- get_mian_kb() -> InlineKeyboardMarkup
- answer_btn(callback) -> InlineKeyboardButton
- get_like_kb(task_id, answer_button: bool = True) -> InlineKeyboardMarkup
- next_btn(text: str) -> InlineKeyboardMarkup
- reg_btn(text: str) -> InlineKeyboardMarkup
- pay_btn(text: str) -> InlineKeyboardMarkup
- redirect_account_btn() -> InlineKeyboardMarkup
- redirect_wheel_btn() -> InlineKeyboardMarkup

## keyboards/reply_keyboards.py
- get_menu_kb() -> ReplyKeyboardMarkup
- get_main_menu_kb() -> ReplyKeyboardMarkup
- get_settings_kb() -> ReplyKeyboardMarkup
- get_info_kb() -> ReplyKeyboardMarkup
- get_support_kb() -> ReplyKeyboardMarkup
- get_contact_btn() -> ReplyKeyboardMarkup
- pay_btn(text: str) -> ReplyKeyboardMarkup
- cancel_btn() -> ReplyKeyboardMarkup
- cancel_btn_with_icon() -> ReplyKeyboardMarkup
- buy_life_btn() -> ReplyKeyboardMarkup

## keyboards/for_questions.py
- get_yes_no_kb() -> ReplyKeyboardMarkup
