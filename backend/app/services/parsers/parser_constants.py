from app.models.price_record import Market, PriceType


MARKET_SHEETS = {
    "Rynek pierwotny": Market.PRIMARY,
    "Rynek wtórny": Market.SECONDARY,
}
HISTORICAL_SHEET = "Ceny historyczne rynek wtórny"
QUARTERS = {"I": 1, "II": 2, "III": 3, "IV": 4}
PRICE_TYPE_LABELS = {
    PriceType.OFFER: {"ceny ofertowe", "offer prices"},
    PriceType.TRANSACTION: {"ceny transakcyjne", "transaction prices"},
}
IGNORED_AGGREGATE_CITIES = {
    "10 miast",
    "6 miast bez Warszawy",
    "7 miast",
}
