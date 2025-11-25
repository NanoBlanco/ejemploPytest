import pytest
from unittest.mock import MagicMock

@pytest.fixture
def mock_payment_gateway():
    return True

@pytest.fixture
def mock_inventory_system():
    return True

@pytest.fixture
def sample_order():
    return {
        "order_id":101,
        "product_id": 50,
        "quantity": 2,
        "amount": 25.20,
        "card_token": "tok_visa_123"
    }