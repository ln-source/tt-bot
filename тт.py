import random
import telebot
from telebot import types

# Ваш токен (рекомендується оновити його в @BotFather з міркувань безпеки)
TOKEN = '8662192814:AAEsfA2YasSRMyVNz7UQul_-sHzf45y626Y'
bot = telebot.TeleBot(TOKEN)




# Завдання 1. Кидок кубика
def roll_dice():
    return random.randint(1, 6)


# Завдання 2. Підкидання монетки
def flip_coin():
    return random.choice(["Орел", "Решка"])


# Завдання 3. Генератор паролів (8 цифр)
def generate_password():
    return ''.join(random.choices('0123456789', k=8))




# Завдання 4. Генератор побажань
def generate_wish():
    wishes = [
        "Гарного дня!",
        "Успіхів у навчанні!",
        "Нехай сьогодні все вдається!",
        "Чудового настрою!",
        "Море позитиву та енергії на весь день!"
    ]
    return random.choice(wishes)


# Завдання 5. Генератор жартів
def generate_joke():
    jokes = [
        (
            "Програміст — це людина, яка вирішує проблему, "
            "про яку ви не знали, способом, якого ви не розумієте."
        ),
        "— Як справи?\n— Як у казці: чим далі, тим страшніше.",
        (
            "Секрет ідеальної фігури простий: їжте все, що хочете, "
            "але без хліба, цукру, жиру і після 18:00 лише воду."
        ),
        (
            "Коли я дивлюся на своє життя, розумію, "
            "що сценарист явно на імпровізації."
        )
    ]
    return random.choice(jokes)


# Завдання 6. Випадковий факт
def generate_fact():
    facts = [
        "Восьминоги мають три серця та блакитну кров.",
        (
            "Мед ніколи не псується. Археологи знаходили їстівний мед "
            "у гробницях віком понад 3000 років."
        ),
        "На Венері доба триває довше, ніж рік.",
        "Акули з'явилися на Землі раніше, ніж дерева."
    ]
    return random.choice(facts)


# Завдання 7. Генератор мотиваційних цитат
def generate_quote():
    quotes = [
        "Шлях у тисячу миль починається з першого кроку.",
        "Не помиляється лише той, хто нічого не робить.",
        "Твій єдиний ліміт — це ти сам.",
        "Сьогоднішні зусилля — це завтрашні результати."
    ]
    return random.choice(quotes)


# Завдання 8. Передбачення майбутнього
def predict_future():
    predictions = [
        "Сьогодні буде вдалий день.",
        "На тебе чекає приємний сюрприз.",
        "Скоро дізнаєшся цікаву новину.",
        "Увечері на тебе чекає гарна зустріч або розмова."
    ]
    return random.choice(predictions)


# Завдання 9. Випадковий комплімент
def generate_compliment():
    compliments = [
        "У тебе чудове почуття гумору!",
        "Ти сьогодні виглядаєш просто неймовірно!",
        "З тобою дуже приємно спілкуватися.",
        "Твоя наполегливість викликає захоплення!"
    ]
    return random.choice(compliments)


# Завдання 10. Випадкова ціль на день
def daily_challenge():
    challenges = [
        "Прочитай 10 сторінок книги.",
        "Зроби 20 присідань.",
        "Вивчи 5 нових англійських слів.",
        "Випий протягом дня 1.5 літра чистої води.",
        "Напиши старому другу та запитай, як у нього справи."
    ]
    return random.choice(challenges)





def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = [
        "🎲 Кинути кубик", "🪙 Підкинути монетку",
        "🔐 Генератор пароля", "✨ Побажання",
        "😂 Жарт", "🧠 Цікавий факт",
        "🔥 Мотивація", "🔮 Передбачення",
        "💖 Комплімент", "🎯 Ціль на день"
    ]
    markup.add(*buttons)
    return markup


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        (
            "Привіт! Я бот-генератор. "
            "Обирай потрібну функцію на клавіатурі нижче 👇"
        ),
        reply_markup=main_keyboard()
    )


@bot.message_handler(content_types=['text'])
def handle_text(message):
    text = message.text

    if text == "🎲 Кинути кубик":
        bot.send_message(
            message.chat.id,
            f"🎲 Випало число: *{roll_dice()}*",
            parse_mode="Markdown"
        )
    elif text == "🪙 Підкинути монетку":
        bot.send_message(
            message.chat.id,
            f"🪙 Результат: *{flip_coin()}*",
            parse_mode="Markdown"
        )
    elif text == "🔐 Генератор пароля":
        bot.send_message(
            message.chat.id,
            f"🔐 Твій пароль: `{generate_password()}`",
            parse_mode="Markdown"
        )
    elif text == "✨ Побажання":
        bot.send_message(message.chat.id, f"✨ {generate_wish()}")
    elif text == "😂 Жарт":
        bot.send_message(message.chat.id, f"😂 {generate_joke()}")
    elif text == "🧠 Цікавий факт":
        bot.send_message(message.chat.id, f"🧠 {generate_fact()}")
    elif text == "🔥 Мотивація":
        bot.send_message(message.chat.id, f"🔥 {generate_quote()}")
    elif text == "🔮 Передбачення":
        bot.send_message(message.chat.id, f"🔮 {predict_future()}")
    elif text == "💖 Комплімент":
        bot.send_message(message.chat.id, f"💖 {generate_compliment()}")
    elif text == "🎯 Ціль на день":
        bot.send_message(
            message.chat.id,
            f"🎯 Твій челендж: {daily_challenge()}"
        )
    else:
        bot.send_message(
            message.chat.id,
            "Будь ласка, скористайся кнопками меню 👇",
            reply_markup=main_keyboard()
        )


if __name__ == '__main__':
    print("Бот успішно запущений...")
    bot.infinity_polling()
