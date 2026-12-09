from __future__ import annotations

from collections.abc import Iterator

import pytest
from app.main import create_app
from fastapi.testclient import TestClient


@pytest.fixture
def app_client(sample_records) -> Iterator[TestClient]:
    app = create_app(sample_records)
    with TestClient(app) as c:
        yield c


class TestHealthEndpoint:
    def test_health_returns_200(self, app_client):
        resp = app_client.get("/api/health")
        assert resp.status_code == 200
        assert resp.json()["status"] == "ok"


class TestOpenAPIDocumentation:
    def test_endpoints_document_response_models(self, app_client):
        openapi = app_client.get("/api/openapi.json").json()
        paths = openapi["paths"]
        schemas = openapi["components"]["schemas"]

        assert (
            paths["/api/cities/"]["get"]["responses"]["200"]["content"][
                "application/json"
            ]["schema"]["$ref"]
            == "#/components/schemas/CitiesResponse"
        )
        assert (
            paths["/api/prices/"]["get"]["responses"]["200"]["content"][
                "application/json"
            ]["schema"]["$ref"]
            == "#/components/schemas/PriceRecordsResponse"
        )
        assert (
            paths["/api/prices/summary"]["get"]["responses"]["200"]["content"][
                "application/json"
            ]["schema"]["$ref"]
            == "#/components/schemas/PriceSummary"
        )
        assert (
            paths["/api/prices/compare"]["get"]["responses"]["200"]["content"][
                "application/json"
            ]["schema"]["$ref"]
            == "#/components/schemas/PriceComparison"
        )
        assert paths["/api/prices/"]["get"]["description"]
        assert schemas["PriceRecordsResponse"]["description"]


class TestCitiesEndpoint:
    def test_cities_returns_list(self, app_client):
        resp = app_client.get("/api/cities/")
        assert resp.status_code == 200
        data = resp.json()
        assert "cities" in data
        assert data["count"] >= 0

    def test_cities_have_city_name(self, app_client):
        resp = app_client.get("/api/cities/")
        assert resp.status_code == 200
        for city in resp.json()["cities"]:
            assert "city" in city


class TestPricesEndpoint:
    @pytest.mark.parametrize("city,expect_status", [
        ("Warszawa",    200),
        ("Kraków",      200),
        ("nieistniejace", 404),
    ])
    def test_prices_by_city(self, app_client, city, expect_status):
        resp = app_client.get(f"/api/prices/?city={city}")
        assert resp.status_code == expect_status

    def test_prices_returns_records_list(self, app_client):
        resp = app_client.get("/api/prices/?city=Warszawa")
        assert resp.status_code == 200
        data = resp.json()
        assert "records" in data
        assert isinstance(data["records"], list)
        assert len(data["records"]) > 0

    def test_prices_filter_by_market(self, app_client):
        resp = app_client.get("/api/prices/?city=Warszawa&market=secondary")
        assert resp.status_code == 200
        for record in resp.json()["records"]:
            assert record["market"] == "secondary"

    def test_prices_filter_by_price_type(self, app_client):
        resp = app_client.get("/api/prices/?city=Warszawa&price_type=transaction")
        assert resp.status_code == 200
        for record in resp.json()["records"]:
            assert record["price_type"] == "transaction"

    def test_prices_include_average_negotiation_percentage_only_for_transactions(
        self,
        app_client,
    ):
        resp = app_client.get(
            "/api/prices/?city=Warszawa&market=secondary&price_type=transaction"
        )

        assert resp.status_code == 200
        records = resp.json()["records"]
        record = next(
            item
            for item in records
            if item["year"] == 2023 and item["quarter"] == 1
        )
        assert record["average_negotiation_pct"] == -8.63

        offer_response = app_client.get(
            "/api/prices/?city=Warszawa&market=secondary&price_type=offer"
        )
        offer_record = next(
            item
            for item in offer_response.json()["records"]
            if item["year"] == 2023 and item["quarter"] == 1
        )
        assert offer_record["average_negotiation_pct"] is None

        primary_response = app_client.get(
            "/api/prices/?city=Warszawa&market=primary&price_type=offer"
        )
        primary_record = next(
            item
            for item in primary_response.json()["records"]
            if item["year"] == 2023 and item["quarter"] == 1
        )
        assert primary_record["average_negotiation_pct"] is None

    @pytest.mark.parametrize("bad_market", ["wrong", "both", "123"])
    def test_prices_invalid_market_returns_422(self, app_client, bad_market):
        resp = app_client.get(f"/api/prices/?city=Warszawa&market={bad_market}")
        assert resp.status_code == 422

    def test_prices_rejects_reversed_year_range(self, app_client):
        resp = app_client.get(
            "/api/prices/?city=Warszawa&year_from=2024&year_to=2023"
        )

        assert resp.status_code == 400

    def test_summary_rejects_invalid_price_type(self, app_client):
        resp = app_client.get(
            "/api/prices/summary?city=Warszawa&price_type=invalid"
        )

        assert resp.status_code == 422

    def test_compare_rejects_invalid_market(self, app_client):
        resp = app_client.get(
            "/api/prices/compare?city_a=Warszawa&city_b=Kraków&market=invalid"
        )

        assert resp.status_code == 422

    def test_prices_filter_by_year(self, app_client):
        resp = app_client.get("/api/prices/?city=Warszawa&year_from=2023&year_to=2023")
        assert resp.status_code == 200
        for record in resp.json()["records"]:
            assert record["year"] == 2023


class TestSummaryEndpoint:
    @pytest.mark.parametrize("city,expected_status", [
        ("Warszawa", 200),
        ("Kraków",   200),
        ("xyz_unknown", 404),
    ])
    def test_summary_status(self, app_client, city, expected_status):
        resp = app_client.get(
            f"/api/prices/summary?city={city}&market=secondary&price_type=transaction"
        )
        assert resp.status_code == expected_status

    def test_summary_has_required_fields(self, app_client):
        resp = app_client.get(
            "/api/prices/summary?city=Warszawa&market=secondary&price_type=transaction"
        )
        data = resp.json()
        for field in ["city", "latest_price", "min_price", "max_price", "records_count"]:
            assert field in data


class TestCompareEndpoint:
    def test_compare_two_cities(self, app_client):
        resp = app_client.get(
            "/api/prices/compare?city_a=Warszawa&city_b=Kraków&market=secondary&price_type=transaction"
        )
        assert resp.status_code == 200
        data = resp.json()
        assert "city_a" in data
        assert "city_b" in data
        assert "difference_pln" in data

    def test_compare_unknown_city_returns_404(self, app_client):
        resp = app_client.get(
            "/api/prices/compare?city_a=Warszawa&city_b=NieznaneMiasto&market=secondary&price_type=transaction"
        )
        assert resp.status_code == 404

    def test_compare_rejects_the_same_city(self, app_client):
        resp = app_client.get(
            "/api/prices/compare?city_a=Warszawa&city_b=WARSZAWA"
        )

        assert resp.status_code == 400
