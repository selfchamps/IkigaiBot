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


msg = Message()
btn_text = Button()
