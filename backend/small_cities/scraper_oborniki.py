import re
import urllib.parse
import urllib.request


def main() -> None:
    olx_url = (
        "https://www.olx.pl/nieruchomosci/mieszkania/sprzedaz/"
        "oborniki-slaskie/?search%5Border%5D=created_at:desc"
    )
    olx_request = urllib.request.Request(
        olx_url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        },
    )
    with urllib.request.urlopen(olx_request, timeout=20) as response:
        olx_html = response.read().decode("utf-8")

    olx_prices = _parse_prices(olx_html)
    _print_prices("OLX", olx_prices)

    marketplace_url = (
        "https://nieruchomosci-online.pl/szukaj.html?3,mieszkanie,sprzedaz,,"
        + urllib.parse.quote("Oborniki Śląskie")
    )
    marketplace_request = urllib.request.Request(
        marketplace_url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
    )
    with urllib.request.urlopen(marketplace_request, timeout=20) as response:
        marketplace_html = response.read().decode("utf-8")

    marketplace_prices = _parse_prices(marketplace_html, decimal_separator=",")
    _print_prices("Nieruchomości-online", marketplace_prices)


def _parse_prices(html: str, decimal_separator: str = "") -> list[float]:
    price_pattern = (
        r"([\d\s,]+)\s*zł/m"
        if decimal_separator
        else r"([\d\s]+)\s*zł/m"
    )
    prices = []
    for match in re.findall(price_pattern, html):
        normalized = match.replace(" ", "").replace("\xa0", "")
        if decimal_separator:
            normalized = normalized.replace(",", ".")
        try:
            prices.append(float(normalized))
        except ValueError:
            continue
    return prices


def _print_prices(source: str, prices: list[float]) -> None:
    print(f"{source}: znaleziono {len(prices)} ofert. Ceny: {prices}")
    if prices:
        print(f"Średnia {source}: {sum(prices) / len(prices)}")


if __name__ == "__main__":
    main()
