import json
from pathlib import Path

DATASET_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "nbp_prices_dataset.json"
)


def main() -> None:
    with DATASET_PATH.open("r", encoding="utf-8") as file:
        data = json.load(file)

    data["records"] = [
        record
        for record in data["records"]
        if record["city"] != "oborniki-slaskie"
    ]

    with DATASET_PATH.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

    print(f"Usunięto dane Obornik Śląskich. Pozostałe rekordy: {len(data['records'])}")


if __name__ == "__main__":
    main()
