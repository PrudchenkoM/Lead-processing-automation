def is_valid_lead(lead):

    if lead["name"] == "":
        return False

    if lead["budget"] <= 0:
        return False

    return True


def get_lead_status(lead):

    if lead["budget"] >= 200000:
        return "🔥 VIP"

    else:
        return "Regular"


def create_message(lead, status):

    message = f"""
📩 Новая заявка

👤 Клиент: {lead["name"]}
🛠 Услуга: {lead["service"]}
💰 Бюджет: {lead["budget"]}
📍 Источник: {lead["source"]}

Статус: {status}
"""

    return message