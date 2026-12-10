# Day 4 – CSV Ingestion and Source Rights

## 1. Objective
To import business data from CSV files, validate mandatory fields, and restrict unapproved data providers.

## 2. Implementation
- Created `connectors/csv_import.py`.
- Used Python CSV DictReader.
- Validated required headers.
- Trimmed unnecessary spaces.
- Rejected rows with missing mandatory values.
- Created `source_permissions.csv`.
- Added provider permission checks.

## 3. Test Results

| Test | Expected | Actual |
|---|---|---|
| Valid CSV rows | 4 accepted | 4 accepted |
| Invalid CSV rows | 1 rejected | 1 rejected |
| Missing name | Reject row | Rejected |
| Missing city header | Reject file | Rejected |
| Google Places | Blocked | Blocked |
| LinkedIn | Blocked | Blocked |
| IndiaMART | Blocked | Blocked |

## 4. Dependencies
- Python 3
- Python csv module (standard library)

## 5. Limitations
- External providers remain disabled until approval.
- Provider permission checks must be enforced before actual external integration.
- Provider policies and permissions require review and approval.

## 6. Daily Working Hours
[Enter your actual working hours]

## 7. Git Commit Hash
[Add after committing]

## 8. Blockers
[Write any blockers or None]

## 9. Next Steps
- Connect CSV importer to the existing workflow.
- Run final tests.
- Commit and push changes to GitHub.