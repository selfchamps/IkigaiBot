from aiogram import types


async def set_default_commands(bot):
    await bot.set_my_commands(
        [
            types.BotCommand(command='start', description='Страт'),
            types.BotCommand(command='help', description='Справка')
        ]
    )
