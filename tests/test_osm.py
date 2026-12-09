import unittest
import requests
from unittest.mock import Mock, patch

from connectors.osm import fetch


class TestOSM(unittest.TestCase):

    @patch("connectors.osm.requests.post")
    def test_timeout(self, mock_post):

        mock_post.side_effect = requests.exceptions.Timeout(
            "Simulated API timeout"
        )

        with self.assertRaises(requests.exceptions.Timeout):
            fetch("Pune", "restaurant", 3)

        self.assertEqual(mock_post.call_count, 1)

        print("\nTimeout correctly detected.")
        print("No records were invented.")

    @patch("connectors.osm.time.sleep")
    @patch("connectors.osm.requests.post")
    def test_429_controlled_retry(self, mock_post, mock_sleep):

        first_response = Mock()
        first_response.status_code = 429
        first_response.headers = {"Retry-After": "5"}
        first_response.raise_for_status.side_effect = (
            requests.exceptions.HTTPError("HTTP 429")
        )

        second_response = Mock()
        second_response.status_code = 200
        second_response.raise_for_status.return_value = None

        second_response.json.return_value = {
            "elements": [
                {
                    "type": "node",
                    "id": 12345,
                    "lat": 18.52,
                    "lon": 73.85,
                    "tags": {
                        "name": "Test Restaurant",
                        "amenity": "restaurant"
                    }
                }
            ]
        }

        mock_post.side_effect = [
            first_response,
            second_response
        ]

        records = fetch("Pune", "restaurant", 3)

        self.assertEqual(len(records), 1)
        self.assertEqual(mock_post.call_count, 2)
        mock_sleep.assert_called_once_with(5.0)

        print("\nHTTP 429 detected.")
        print("Controlled retry successful.")


if __name__ == "__main__":
    unittest.main()