Day 03 – Test Evidence

1. API Timeout Test

* Simulated an API timeout using a mock response.
* Timeout exception was detected correctly.
* No repeated requests were made.
* No records were invented.

Status: PASSED

2. HTTP 429 Test

* Simulated HTTP 429 (Too Many Requests).
* Connector waited for the specified 5-second delay.
* Only one controlled retry was performed.
* Successful mocked response was processed.

Status: PASSED

3. HTTP 503 Test

* Simulated HTTP 503 (Service Unavailable).
* Connector waited 2 seconds before retrying.
* Only one controlled retry was performed.
* Successful mocked response was processed.

Status: PASSED

4. Test Execution Summary

Command executed:

python -m unittest tests/test_osm.py -v

Result:

* Total tests: 3
* Passed: 3
* Failed: 0
* Errors: 0

All timeout and controlled retry tests passed.

Overall Status: PASSED