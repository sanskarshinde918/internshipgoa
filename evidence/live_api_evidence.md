Day 03 – Live API Evidence

1. Goa Fixture Demonstration

* Selected city: Goa
* Fixture: B (goa.json)
* Synthetic records: 2
* Fixture selection: Successful

Status: PASSED

2. Pune Fixture Demonstration

* Selected city: Pune
* Fixture: A (pune.json)
* Synthetic records: 3
* Fixture selection: Successful

Status: PASSED

3. Live OpenStreetMap Demonstration – Goa

* Selected city: Goa
* Category: restaurant
* Requested limit: 3
* Live records retrieved: 3

Source ID	Business Name
node/487081098	Banan Republic Cavala
node/487081099	Britto’s
node/487236309	Sussegad Souza

Status: PASSED

4. Live OpenStreetMap Demonstration – Pune

* Selected city: Pune
* Category: restaurant
* Requested limit: 3
* Live records retrieved: 3

Source ID	Business Name
node/283163978	The Charcoal Pit
node/283166314	The Great Punjab
node/342117176	Anand Thali

Status: PASSED

5. Interactive Program Verification

The application was updated to request:

* City (Pune/Goa)
* Record limit
* Mode (fixture/live)

Additional verification:

* Both city fixtures loaded correctly.
* Fixture record limit was verified using a limit of 1.
* Pune live mode successfully retrieved 3 records.
* Some live requests returned HTTP 502, while a later request succeeded.

6. Data Attribution

Live data source: OpenStreetMap

Attribution: © OpenStreetMap contributors

Licence: Open Database Licence (ODbL).

Website: https://www.openstreetmap.org/copyright

Fixture records are synthetic demonstration data and are separate from live OpenStreetMap records.

Overall Status: PASSED