from app.services.data_service import TrafficDataService


def test_normalize_handles_mixed_schema():
    service = TrafficDataService(url="http://example.com")
    rows = [
        {
            "datetime": "2026-01-01T08:00:00",
            "trafficStatus": "freeFlow",
            "averageVehicleSpeed": 45,
            "travelTime": 100,
            "geo_point_2d": {"lat": 48.1, "lon": -1.6},
        },
        {
            "datetime": "2026-01-01T08:00:00",
            "trafficstatus": "heavy",
            "averagevehiclespeed": 25,
            "traveltime": 180,
            "geo_point_2d": {"latitude": 48.2, "longitude": -1.7},
        },
    ]
    df = service.normalize(rows)
    assert len(df) == 2
    assert set(df["traffic"].tolist()) == {"freeFlow", "heavy"}
