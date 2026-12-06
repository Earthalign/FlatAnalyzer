from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "FlatAnalyzer API"
    app_version: str = "1.0.0"
    debug: bool = False

    nbp_dataset_url: str = "https://static.nbp.pl/dane/rynek-nieruchomosci/ceny_mieszkan.xlsx"

    allowed_origins: list[str] = [
        "https://earthalign.github.io",
    ]

    model_config = SettingsConfigDict(env_prefix="FLAT_")


settings = Settings()