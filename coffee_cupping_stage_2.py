# === Stage 2: Проверка полей ===
# Project: CoffeeCupping
def normalize_text(value):
    if value is None:
        return ""
    return " ".join(str(value).strip().lower().split())


def normalize_date(value):
    if value is None:
        return ""
    text = str(value).strip()
    formats = ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y", "%B %d, %Y", "%d %B %Y")
    for fmt in formats:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def validate_party(name, country, roast, date):
    errors = {}
    name = normalize_text(name)
    country = normalize_text(country)
    roast = normalize_text(roast)
    date = normalize_date(date)
    if not name:
        errors["name"] = "Party name is required."
    if not country:
        errors["country"] = "Country is required."
    if not roast:
        errors["roast"] = "Roast level is required."
    if not date:
        errors["date"] = "Roast date is required."
    return name, country, roast, date, errors
