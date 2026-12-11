import csv

def ingest_customers():

    file_path = "data/customers.csv"

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)
        customers = list(reader)

    print("Ingestion completed!")
    print(f"Total records: {len(customers)}")

    missing_values = sum(
        1
        for customer in customers
        if any(value == "" for value in customer.values())
    )

    print(f"Records with missing values: {missing_values}")


if __name__ == "__main__":
    ingest_customers()