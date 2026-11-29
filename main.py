from datetime import datetime, date

VALID_TYPES = {"lost", "found"}
REQUIRED_FIELDS = ["category", "description", "location", "date"]


def validate_date(date_text):
    """Return a date object if date_text is a valid YYYY-MM-DD date, else raise ValueError."""
    try:
        parsed = datetime.strptime(date_text, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"Invalid date '{date_text}'. Use YYYY-MM-DD, e.g. 2026-09-15.")

    if parsed > date.today():
        raise ValueError("Date cannot be in the future.")
    return parsed


def create_report(report_id, report_type, category, description, location, date_text):
    """Validate the inputs and return a report dictionary."""
    report_type = report_type.strip().lower()
    if report_type not in VALID_TYPES:
        raise ValueError("Type must be 'lost' or 'found'.")

    fields = {
        "category": category,
        "description": description,
        "location": location,
        "date": date_text,
    }
    for name in REQUIRED_FIELDS:
        if not fields[name] or not fields[name].strip():
            raise ValueError(f"'{name}' cannot be empty.")

    validate_date(fields["date"].strip())

    return {
        "id": report_id,
        "type": report_type,
        "category": category.strip(),
        "description": description.strip(),
        "location": location.strip(),
        "date": date_text.strip(),
        "status": "Open",
    }
# Test 1: a valid report
good = create_report("L101", "lost", "Electronics", "Black wireless earbuds", "Metro Station", "2026-09-15")
print("Created:", good)

# Test 2: bad inputs, each should be rejected
bad_inputs = [
    ("L102", "lost", "", "Black wallet", "Library", "2026-09-15"),             # empty category
    ("L103", "lost", "Wallet", "Brown wallet", "Library", "2026-02-30"),       # impossible date
    ("L104", "lost", "Wallet", "Brown wallet", "Library", "15-09-2026"),       # wrong format
    ("L105", "stolen", "Wallet", "Brown wallet", "Library", "2026-09-15"),     # invalid type
    ("L106", "lost", "Wallet", "Brown wallet", "Library", "2030-01-01"),       # future date
]

for item in bad_inputs:
    try:
        create_report(*item)
        print("ERROR: this should have been rejected:", item)
    except ValueError as error:
        print("Rejected correctly:", error)