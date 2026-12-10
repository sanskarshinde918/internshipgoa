import csv


REQUIRED_FIELDS = [
    "name",
    "country",
    "city",
    "industry",
    "source_ref"
]

def require_provider_enabled(provider, permissions_file="source_permissions.csv"):

    with open(permissions_file, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        required_headers = {"provider", "access", "decision"}

        if not reader.fieldnames or not required_headers.issubset(reader.fieldnames):
            raise ValueError("Invalid permissions CSV headers")

        matches = [
            row for row in reader
            if row["provider"].strip().lower() == provider.strip().lower()
        ]

    if len(matches) != 1:
        raise PermissionError(
            f"{provider} is not approved or has an invalid permission record"
        )

    permission = matches[0]

    if (
        permission["decision"].strip().upper() != "APPROVED"
        or permission["access"].strip().upper() != "APPROVED"
    ):
        raise PermissionError(f"{provider} is DISABLED. Approval required.")

    return True
def import_csv(file_path):
    accepted = []
    rejected = []

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file has no header")

        headers = [h.strip() for h in reader.fieldnames]

        if len(headers) != len(set(headers)):
            raise ValueError("Duplicate CSV headers found")

        missing_headers = [
            field for field in REQUIRED_FIELDS
            if field not in headers
        ]

        if missing_headers:
            raise ValueError(
                f"Missing required headers: {missing_headers}"
            )

        for row_number, row in enumerate(reader, start=2):
            cleaned_row = {
                key.strip(): (value.strip() if value else "")
                for key, value in row.items()
                if key is not None
            }

            missing_values = [
                field for field in REQUIRED_FIELDS
                if not cleaned_row.get(field, "")
            ]

            if missing_values:
                rejected.append({
                    "row": row_number,
                    "reason": f"Missing values: {missing_values}"
                })
            else:
                accepted.append(cleaned_row)

    return accepted, rejected

if __name__ == "__main__":

    accepted, rejected = import_csv(
        "data/fixtures/day04_test.csv"
    )

    print("Accepted rows:", len(accepted))
    print("Rejected rows:", len(rejected))

    for error in rejected:
        print(error)

    providers = ["Google Places", "LinkedIn", "IndiaMART"]

    for provider in providers:
        try:
            require_provider_enabled(provider)
            print(provider, ": ENABLED")

        except PermissionError as error:
            print("Provider blocked:", error)

    print("\nTesting missing header:")

    try:
        import_csv("data/fixtures/missing_header.csv")
        print("ERROR: Missing header was not detected")

    except ValueError as error:
        print("Correctly rejected:", error)