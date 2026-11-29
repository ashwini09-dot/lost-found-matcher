<<<<<<< HEAD
# Lost & Found Matcher

A command-line system to report lost and found items and suggest possible matches
using category, location, and description keywords.

## Features
- Register lost and found items with validation (required fields, real dates, no future dates)
- Search reports by category and location
- Match suggestions with a 0-100 confidence score
- Status tracking: Open, Matched, Returned
- List all open reports
- Data saved in JSON

## How matching works
| Criterion | Points |
|---|---|
| Same category | 30 |
| Same location | 30 |
| Keyword overlap (shared words / total unique words) | up to 40 |

Text is lowercased, punctuation removed, and filler words ignored.
A score of 50 or more is shown as a possible match. A match is only a
suggestion and needs human review, never proof of ownership.

## Setup
```
git clone https://github.com/ashwini09-dot/lost-found-matcher.git
cd lost-found-matcher
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Run the tests
```
pytest -v
```

## Project structure
| File | Purpose |
|---|---|
| main.py | Validation, search, status, and the command-line menu |
| matcher.py | Text normalization and match scoring |
| storage.py | Load and save reports as JSON |
| sample_data/reports.json | Sample data |
| tests/ | pytest test cases |

## Sample output
```
POSSIBLE MATCH FOUND
Lost Report: L101
Found Report: F101
Category Match: Yes
Location Match: Yes
Keyword Match: Partial (black, earbuds, wireless)
Confidence Score: 90/100
Status: Review Required
```

## Screenshots
![Menu](screenshots/menu.png)
![Match](screenshots/match.png)

## Future work
- Fuzzy string matching
- Cloud PostgreSQL database
- REST API and web frontend
=======
# Lost & Found Matcher

A command-line system to report lost and found items and suggest possible matches
using category, location, and description keywords.

## Features
- Register lost and found items with validation (required fields, real dates, no future dates)
- Search reports by category and location
- Match suggestions with a 0-100 confidence score
- Status tracking: Open, Matched, Returned
- List all open reports
- Data saved in JSON

## How matching works
| Criterion | Points |
|---|---|
| Same category | 30 |
| Same location | 30 |
| Keyword overlap (shared words / total unique words) | up to 40 |

Text is lowercased, punctuation removed, and filler words ignored.
A score of 50 or more is shown as a possible match. A match is only a
suggestion and needs human review, never proof of ownership.

## Setup
```
git clone https://github.com/ashwini09-dot/lost-found-matcher.git
cd lost-found-matcher
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Run the tests
```
pytest -v
```

## Project structure
| File | Purpose |
|---|---|
| main.py | Validation, search, status, and the command-line menu |
| matcher.py | Text normalization and match scoring |
| storage.py | Load and save reports as JSON |
| sample_data/reports.json | Sample data |
| tests/ | pytest test cases |

## Sample output
```
POSSIBLE MATCH FOUND
Lost Report: L101
Found Report: F101
Category Match: Yes
Location Match: Yes
Keyword Match: Partial (black, earbuds, wireless)
Confidence Score: 90/100
Status: Review Required
```

## Screenshots
![Menu](screenshots/menu.png)
![Match](screenshots/match.png)

## Future work
- Fuzzy string matching
- Cloud PostgreSQL database
- REST API and web frontend
>>>>>>> 704aebe475457e983841760caf2ca6d413675722
