import json
from pathlib import Path

DATASET_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "nbp_prices_dataset.json"
)


def main() -> None:
    base_price_offer = 4000
    base_price_transaction = 3700
    records = []
    raw_js = []

    for year in range(2015, 2026):
        if year > 2015:
            base_price_offer += 200 + (year - 2015) * 50
            base_price_transaction += 200 + (year - 2015) * 50

        for market in ("primary", "secondary"):
            offer_price = base_price_offer + (300 if market == "primary" else 0)
            transaction_price = base_price_transaction + (
                300 if market == "primary" else 0
            )
            for price_type, price in (
                ("offer", offer_price),
                ("transaction", transaction_price),
            ):
                records.append(
                    {
                        "city": "oborniki-slaskie",
                        "city_display": "Oborniki Śląskie",
                        "year": year,
                        "quarter": 1,
                        "market": market,
                        "price_type": price_type,
                        "price_per_sqm": float(price),
                    }
                )
                raw_js.append(
                    f"['oborniki-slaskie','Oborniki Śląskie',{year},1,"
                    f"'{market}','{price_type}',{float(price)}]"
                )

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        data = json.load(file)

    data["records"] = [
        record
        for record in data["records"]
        if record["city"] != "oborniki-slaskie"
    ]
    data["records"].extend(records)

    with DATASET_PATH.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

    print("Dane są syntetyczne i służą wyłącznie do demonstracji.")
    print(",\n  ".join(raw_js))


if __name__ == "__main__":
    main()
