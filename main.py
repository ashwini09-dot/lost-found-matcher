from datetime import datetime, date
from matcher import normalize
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
VALID_STATUSES = {"Open", "Matched", "Returned"}


def search_reports(reports, category=None, location=None):
    """Return reports that match the given category and/or location."""
    results = []
    for report in reports:
        if category and normalize(category) != normalize(report["category"]):
            continue
        if location and normalize(location) not in normalize(report["location"]):
            continue
        results.append(report)
    return results


def update_status(reports, report_id, new_status):
    """Change the status of the report with the given ID."""
    new_status = new_status.strip().capitalize()
    if new_status not in VALID_STATUSES:
        raise ValueError("Status must be Open, Matched, or Returned.")

    for report in reports:
        if report["id"] == report_id:
            report["status"] = new_status
            return report
    raise ValueError(f"Report '{report_id}' not found.")


def get_open_reports(reports):
    """Return all reports whose status is Open."""
    return [report for report in reports if report["status"] == "Open"]
def show(title, items):
    print(f"\n{title}")
    for r in items:
        print(f"  {r['id']} | {r['type']:5} | {r['category']:11} | {r['location']:14} | {r['status']}")


if __name__ == "__main__":
    reports = [
        create_report("L101", "lost", "Electronics", "Black wireless earbuds", "Metro Station", "2026-09-15"),
        create_report("F205", "found", "Electronics", "Black wireless earbuds case", "Metro Station", "2026-09-15"),
        create_report("F300", "found", "Wallet", "Brown leather wallet", "Library", "2026-09-14"),
        create_report("L102", "lost", "Wallet", "Brown wallet", "Library", "2026-09-13"),
    ]

    show("Category = electronics:", search_reports(reports, category="electronics"))
    show("Location contains 'metro':", search_reports(reports, location="metro"))
    show("Wallet at Library:", search_reports(reports, category="Wallet", location="library"))

    update_status(reports, "L101", "matched")
    show("Open reports after marking L101 Matched:", get_open_reports(reports))

    for bad in [("L999", "Returned"), ("L102", "lost")]:
        try:
            update_status(reports, *bad)
        except ValueError as error:
            print("\nRejected correctly:", error)
            