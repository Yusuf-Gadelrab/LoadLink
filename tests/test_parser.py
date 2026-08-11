from loadlink.parser import parse_load_tender


def test_parse_load_tender_extracts_sample_fields():
    email = """Subject: Load tender

Origin: San Jose, CA
Destination: Phoenix, AZ
Weight: 18,500 lbs
Pickup Date: 2026-08-17
"""

    assert parse_load_tender(email) == {
        "origin": "San Jose, CA",
        "destination": "Phoenix, AZ",
        "weight_lbs": 18500,
        "pickup_date": "2026-08-17",
    }
