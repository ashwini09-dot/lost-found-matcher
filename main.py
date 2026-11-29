from datetime import datetime, date
from matcher import normalize, match_reports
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
MATCH_THRESHOLD = 50


def find_matches(reports, report_id, min_score=MATCH_THRESHOLD):
    """Find open reports of the opposite type that could match the given report."""
    target = next((r for r in reports if r["id"] == report_id), None)
    if target is None:
        raise ValueError(f"Report '{report_id}' not found.")

    opposite = "found" if target["type"] == "lost" else "lost"
    matches = []
    for other in reports:
        if other["type"] != opposite or other["status"] != "Open":
            continue
        if target["type"] == "lost":
            result = match_reports(target, other)
        else:
            result = match_reports(other, target)
        if result["score"] >= min_score:
            matches.append(result)
    return sorted(matches, key=lambda m: m["score"], reverse=True)


def print_match(m):
    """Print a match in the format shown in the PDF."""
    print("\nPOSSIBLE MATCH FOUND")
    print(f"Lost Report: {m['lost_id']}")
    print(f"Found Report: {m['found_id']}")
    print(f"Category Match: {'Yes' if m['category_match'] else 'No'}")
    print(f"Location Match: {'Yes' if m['location_match'] else 'No'}")
    print(f"Keyword Match: {m['keyword_match']} ({', '.join(m['common_keywords'])})")
    print(f"Confidence Score: {m['score']}/100")
    print("Status: Review Required")
def show(title, items):
    print(f"\n{title}")
    for r in items:
        print(f"  {r['id']} | {r['type']:5} | {r['category']:11} | {r['location']:14} | {r['status']}")



MENU = """
===== LOST & FOUND MATCHER =====
1. Register a lost item
2. Register a found item
3. Search reports
4. Find matches for a report
5. Update report status
6. Show open reports
7. Show all reports
0. Exit
"""


def register(reports, report_type):
    print(f"\n--- Register a {report_type} item ---")
    category = input("Category (e.g. Electronics): ")
    description = input("Description: ")
    location = input("Location: ")
    date_text = input("Date (YYYY-MM-DD): ")
    try:
        new_id = generate_id(reports, report_type)
        report = create_report(new_id, report_type, category, description, location, date_text)
    except ValueError as error:
        print("Could not register:", error)
        return
    reports.append(report)
    save_reports(reports)
    print(f"Saved! Your report ID is {new_id}.")


def search(reports):
    print("\n--- Search (press Enter to skip a filter) ---")
    category = input("Category: ")
    location = input("Location: ")
    show("Search results:", search_reports(reports, category, location))


def matches_menu(reports):
    report_id = input("\nEnter report ID (e.g. L101): ").strip().upper()
    try:
        matches = find_matches(reports, report_id)
    except ValueError as error:
        print(error)
        return
    if not matches:
        print("No possible matches found.")
    for m in matches:
        print_match(m)


def status_menu(reports):
    report_id = input("\nReport ID: ").strip().upper()
    new_status = input("New status (Open / Matched / Returned): ")
    try:
        update_status(reports, report_id, new_status)
    except ValueError as error:
        print(error)
        return
    save_reports(reports)
    print("Status updated.")


def main():
    reports = load_reports()
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            register(reports, "lost")
        elif choice == "2":
            register(reports, "found")
        elif choice == "3":
            search(reports)
        elif choice == "4":
            matches_menu(reports)
        elif choice == "5":
            status_menu(reports)
        elif choice == "6":
            show("Open reports:", get_open_reports(reports))
        elif choice == "7":
            show("All reports:", reports)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from the menu.")


if __name__ == "__main__":
    main()