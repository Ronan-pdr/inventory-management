"""
Tests for restocking API endpoints.
"""
from datetime import datetime

import pytest

import main


@pytest.fixture(autouse=True)
def clear_restock_orders():
    """Reset in-memory restock orders so each test runs in isolation."""
    main.restock_orders.clear()
    yield
    main.restock_orders.clear()


class TestRestockEndpoints:
    """Test suite for restocking-related endpoints."""

    def test_demand_forecast_pricing_fields(self, client):
        """Test that demand forecasts include unit cost and lead time."""
        response = client.get("/api/demand")
        assert response.status_code == 200

        for forecast in response.json():
            assert isinstance(forecast["unit_cost"], (int, float))
            assert isinstance(forecast["lead_time_days"], int)
            assert forecast["unit_cost"] > 0
            assert forecast["lead_time_days"] > 0

    def test_get_restock_orders_empty(self, client):
        """Test getting restock orders when none have been submitted."""
        response = client.get("/api/restock-orders")
        assert response.status_code == 200
        assert response.json() == []

    def test_create_restock_order(self, client):
        """Test submitting a restock order computes totals and lead time."""
        payload = {
            "budget": 5000,
            "items": [
                {"item_sku": "WDG-001", "quantity": 100},
                {"item_sku": "BRG-102", "quantity": 2}
            ]
        }
        response = client.post("/api/restock-orders", json=payload)
        assert response.status_code == 201

        order = response.json()
        assert order["order_number"] == "RST-0001"
        assert order["status"] == "Submitted"
        assert order["budget"] == 5000
        assert len(order["items"]) == 2

        # 100 * 12.50 + 2 * 34.00
        assert abs(order["total_cost"] - 1318.0) < 0.01
        for item in order["items"]:
            assert abs(item["line_total"] - item["quantity"] * item["unit_cost"]) < 0.01

        # Longest item lead time (bearing: 14 days)
        assert order["lead_time_days"] == 14
        submitted = datetime.fromisoformat(order["submitted_date"])
        expected = datetime.fromisoformat(order["expected_delivery"])
        assert (expected - submitted).days == 14

    def test_submitted_order_appears_in_list(self, client):
        """Test that submitted orders are listed, newest first."""
        client.post("/api/restock-orders", json={"budget": 1000, "items": [{"item_sku": "GSK-203", "quantity": 10}]})
        client.post("/api/restock-orders", json={"budget": 1000, "items": [{"item_sku": "FLT-405", "quantity": 10}]})

        response = client.get("/api/restock-orders")
        assert response.status_code == 200

        data = response.json()
        assert len(data) == 2
        assert data[0]["order_number"] == "RST-0002"
        assert data[1]["order_number"] == "RST-0001"

    def test_create_restock_order_over_budget(self, client):
        """Test that orders exceeding the budget are rejected."""
        payload = {"budget": 100, "items": [{"item_sku": "MTR-304", "quantity": 1}]}
        response = client.post("/api/restock-orders", json=payload)
        assert response.status_code == 400
        assert "exceeds budget" in response.json()["detail"]
        assert client.get("/api/restock-orders").json() == []

    def test_create_restock_order_unknown_sku(self, client):
        """Test that unknown SKUs return 404."""
        payload = {"budget": 1000, "items": [{"item_sku": "NOPE-999", "quantity": 1}]}
        response = client.post("/api/restock-orders", json=payload)
        assert response.status_code == 404
        assert "NOPE-999" in response.json()["detail"]

    def test_create_restock_order_zero_quantity(self, client):
        """Test that non-positive quantities are rejected."""
        payload = {"budget": 1000, "items": [{"item_sku": "WDG-001", "quantity": 0}]}
        response = client.post("/api/restock-orders", json=payload)
        assert response.status_code == 400

    def test_create_restock_order_empty_items(self, client):
        """Test that orders without items are rejected."""
        response = client.post("/api/restock-orders", json={"budget": 1000, "items": []})
        assert response.status_code == 400
