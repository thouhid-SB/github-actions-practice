import csv

# this is import section


def load_customers(file_path):
    with open(file_path, "r") as file:
        reader = csv.DictReader(file)
        customers = list(reader)

    return customers


def count_missing_values(customers):
    missing_values = sum(
        1 for customer in customers if any(value == "" for value in customer.values())
    )

    return missing_values


def ingest_customers():
    customers = load_customers("data/customers.csv")

    missing_values = count_missing_values(customers)

    print("Ingestion completed!")
    print(f"Total records: {len(customers)}")
    print(f"Records with missing values: {missing_values}")


if __name__ == "__main__":
    ingest_customers()
