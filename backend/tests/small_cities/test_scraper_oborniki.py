import pytest

from small_cities.scraper_oborniki import _parse_prices


@pytest.mark.parametrize(
    ("html", "decimal_separator", "expected"),
    [
        ("12 345 zł/m²", "", [12345.0]),
        ("10\u00a0170 zł/m²", "", [10170.0]),
        ("10 170,5 zł/m²", ",", [10170.5]),
        ("1 800 EUR/m²", ",", []),
    ],
)
def test_parse_prices(
    html: str,
    decimal_separator: str,
    expected: list[float],
) -> None:
    assert _parse_prices(html, decimal_separator) == expected
