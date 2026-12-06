import json
from pathlib import Path

DATASET_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "nbp_prices_dataset.json"
)

REAL_DATA = [
    {
      "city": "oborniki-slaskie",
      "city_display": "Oborniki Śląskie",
      "year": 2025,
      "quarter": 1,
      "market": "secondary",
      "price_type": "offer",
      "price_per_sqm": 10170.0
    }
]


def main() -> None:
    with DATASET_PATH.open("r", encoding="utf-8") as file:
        data = json.load(file)

    data["records"] = [
        record
        for record in data["records"]
        if record["city"] != "oborniki-slaskie"
    ]
    data["records"].extend(REAL_DATA)

    with DATASET_PATH.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

    print("Zaktualizowano legacy JSON o przykładowy rekord Obornik Śląskich.")


if __name__ == "__main__":
    main()
