def test_customer_count():
    customers = [
        {"customer_id": "1", "name": "John"},
        {"customer_id": "2", "name": "David"},
        {"customer_id": "3", "name": "Sarah"},
    ]

    assert len(customers) == 3


def test_customer_ids_not_missing():
    customers = [
        {"customer_id": "1", "name": "John"},
        {"customer_id": "2", "name": "David"},
    ]

    for customer in customers:
        assert customer["customer_id"] != ""
