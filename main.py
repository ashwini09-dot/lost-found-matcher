from datetime import datetime, date
from matcher import normalize
from storage import load_reports, save_reports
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

def generate_id(reports, report_type):
    """Create the next ID: L101, L102... for lost, F101, F102... for found."""
    prefix = "L" if report_type.strip().lower() == "lost" else "F"
    numbers = [int(r["id"][1:]) for r in reports if r["id"].startswith(prefix)]
    return f"{prefix}{max(numbers, default=100) + 1}"
def show(title, items):
    print(f"\n{title}")
    for r in items:
        print(f"  {r['id']} | {r['type']:5} | {r['category']:11} | {r['location']:14} | {r['status']}")



if __name__ == "__main__":
    reports = load_reports()
    print(f"Loaded {len(reports)} reports from file.")

    if not reports:
        samples = [
            ("lost", "Electronics", "Black wireless earbuds", "Metro Station", "2026-09-15"),
            ("found", "Electronics", "Black wireless earbuds case", "Metro Station", "2026-09-15"),
            ("found", "Wallet", "Brown leather wallet", "Library", "2026-09-14"),
        ]
        for rtype, cat, desc, loc, d in samples:
            new_id = generate_id(reports, rtype)
            reports.append(create_report(new_id, rtype, cat, desc, loc, d))
        save_reports(reports)
        print("Created sample reports and saved them.")

    show("All reports:", reports)