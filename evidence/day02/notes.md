Day 02 – SQL Schema and Relationships

1. References Studied

* SQLBolt: SELECT, WHERE, JOIN, GROUP BY and NULL.
* PostgreSQL Tutorial: Tables, Primary Keys, Foreign Keys and Aggregate Functions.

2. Concepts Learned

Primary Key: A unique identifier for each record in a table.

Foreign Key: Connects two tables and ensures that referenced records exist.

COUNT(DISTINCT business_id): Counts unique business IDs without duplicates.

Parameterized SQL: Uses placeholders to safely pass values into SQL queries.

3. Files Created

* sql/schema.sql
* sql/seed.sql
* src/db_check.py
* evidence/day02/notes.md

4. Test Results

Test	UNExpected Result	Actual Result
Total businesses	30	30
Businesses by city	10 each	10 each
Businesses by industry	6 each	6 each
Observations by source	10 each	10 each
Missing website test	1	Enter actual result
Invalid foreign key	Rejected	Rejected
Total observations	31	Enter actual result
Unique businesses	30	Enter actual result

5. Database Connection

Successfully connected Python to PostgreSQL using psycopg.

6. Commit Information

Commit hash: Add after committing.

7. Time Spent

Actual hours: Add your working hours.

8. Blockers

PostgreSQL password authentication was resolved. Database connection is working.

9. Next Steps

* Verify all SQL tests.
* Integrate the SQL workflow with the existing project.
* Submit evidence and demonstrate the feature.