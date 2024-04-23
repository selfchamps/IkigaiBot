from dataclasses import dataclass


@dataclass(frozen=True)
class Button:
    next: str = "Далее ⏩️"
    registration: str = "РЕГИСТРАЦИЯ ✅"
    pay: str = "ПЕРЕЙТИ К ОПЛАТЕ💵"
    ok: str = "Oк"
    cancel: str = "Отмена"
    answer: str = "Ответить"
    share_contact: str = "ПОДЕЛИТЬСЯ НОМЕРОМ ☎️"
    edit: str = "Редактировать"
    full_text: str = "Полный текст"
    collapse: str = "Свернуть"
    account: str = "Перейти в ЛК"
    wheel: str = "Перейти к колесу баланса"


@dataclass(frozen=True)
class Message:
    # Registration message
    registration: str = ('Поздравляю, ты зарегестрировался! 🎉\n\n'
                         '🪪<i> ЛОГИН:</i> <b>{username}</b>\n'
                         '🔑<i> ПАРОЛЬ</i>: <b>{password}</b>\n\n'
                         'P.S. Для входа в личный кабинет платформы selfchamps.com используй выше указанные данные.\n\n'
                         'Жми «ПЕРЕЙТИ К ОПЛАТЕ 💵»')

    already_registered: str = 'Tы уже зарегистрированный пользователь!'

    # Share phone number
    share_contact: str = ("Для завершения регистрации жми\n «ПОДЕЛИТЬСЯ НОМЕРОМ ☎️».\n"
                          "Этим действием ты даешь разрешение на обработку личной информации "
                          "и соглашаешься с правилами использования бота.")

    # Start trip
    start_alone: str = 'Поздравляем Тебя! Теперь ты участник путешествия.'

    start_group: str = ('Поздравляем Тебя! Теперь ты участник путешествия.\n'
                        'Марафон стартует каждую пятницу при условии набора группы из 5 человек.\n'
                        'Если группа не набирается, то старт переносится на следующую пятницу.\n\n')

    start_individual: str = ('Поздравляем Тебя! Теперь ты участник путешествия.\n'
                             'Твой личный наставник свяжется с тобой в ближайшее время и назначит онлайн встречу.')

    days_before_start: str = 'Количество дней до начала: {delta_weekdays}'

    # Reply task(answer_handler)
    answer: str = "Ответ на задание номре: {task_id}, принят!"

    answer_simple: str = "Твой ответ принят!"

    task_compete: str = ("Ты уже выполнил это задание, если хочешь отредактировать свой ответ,"
                         " тогда заходи в Главное меню -> Профиль -> Мои ответы.")

    write_answer: str = "Напиши свой ответ."

    no_answer: str = "Вы еще не ответили ни на одно задание. 🤷"

    # Answer_edit(answer_edit_handler)
    edit_answer: str = "Ответ на задание номре: {task_id}, успешно изменен!💫"

    re_edit_anser: str = "Ответ на задание номре: {task_id}, повторно изменен!💫"

    # Errors
    error: str = "Что-то пошло не так, обратитесь к администратору!"

    error_send_admin: str = "Что-то пошло не так! Сообщение об ошибке уже направлено администратору."

    error_audio: str = "Ошибка сохранения аудио ответа. ERORR: {_ex}"

    error_start: str = ("Что-то пошло не так, нажмите /start в меню слева. "
                        "Если проблема не устранена, обратитесь в поддержку, нажав пкнет меню /help")

    # Status(registration_handler.py)
    user_status: str = "Статус пользователя: {user_status}."

    # Start(start_handler.py)
    guest: str = "Гость"

    user_init: str = "Новый пользователь инициирован."

    payment_reminder: str = ("Герой, не забудь оплатить путешествие, "
                             "для этого тебе нужно нажать кнопку ПЕРЕЙТИ К ОПЛАТЕ💵, выбрать тариф и оплатить его.")

    # Support(support_handler.py)
    cancel: str = "Ты отменил(а) действие."

    contacting_support: str = "Твое обращение приянто, свяжемся с тобой в ближайшее время."

    # Geo(geo_handler.py)
    time_zone: str = "Твой часовой пояс: {timezone_name} {tz_info}."

    # Like/Dislike(like_handler.py)
    like: str = "Спасибо! Ваше мнене очень важно."
    re_like: str = "Спасибо, Вы уже делились с нами вашим мнением."


msg = Message()
btn_text = Button()
