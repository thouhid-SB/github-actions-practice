import pytest

from src.main import count_missing_values, load_customers


@pytest.fixture
def sample_customers():
    return [
        {"customer_id": "1", "name": "John"},
        {"customer_id": "2", "name": ""},
        {"customer_id": "3", "name": "Sarah"},
    ]


def test_load_customers():
    customers = load_customers("data/customers.csv")

    assert len(customers) == 5
    assert customers[0]["name"] == "John"


def test_count_missing_values(sample_customers):
    assert count_missing_values(sample_customers) == 1


def test_no_missing_values():
    customers = [
        {"customer_id": "1", "name": "John"},
        {"customer_id": "2", "name": "David"},
    ]

    assert count_missing_values(customers) == 0


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_customers("data/nonexistent.csv")


def test_empty_customer_list():
    assert count_missing_values([]) == 0
