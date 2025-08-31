candies = {
    "truffle": {
        "name": "Տռյուֆել",
        "desc": "Շոկոլադե գնդիկներ՝ կակաոյի փոշիով պատված 🍫",
        "price": "500 դրամ / հատ"
    },
    "gata": {
        "name": "Գաթա",
        "desc": "Հայկական ավանդական քաղցրավենիք՝ շաքարով և խմորով 🥮",
        "price": "700 դրամ / հատ"
    },
    "marshmallow": {
        "name": "Մարշմելոու",
        "desc": "Փափուկ սպիտակ քաղցրավենիք՝ հալվող բերանում ☁️",
        "price": "350 դրամ / հատ"
    }
}

# որոնման հոմանիշներ
aliases = {
    "truffle": ["truffle", "տրյուֆել", "трюфель"],
    "gata": ["gata", "գաթա", "гата"],
    "marshmallow": ["marshmallow", "մարշմելոու", "маршмеллоу"]
}

# որոնման ֆունկցիա
def find_candy(query: str):
    query = query.lower().strip()
    for key, names in aliases.items():
        if query in names:
            return candies.get(key)
    return None