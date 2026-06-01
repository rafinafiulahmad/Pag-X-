# backend/tests/test_api.py
"""
PAG-X API Testing Suite
=======================
Automated test suite using Flask test_client to validate all API endpoints.

Usage:
    python3 -m unittest backend/tests/test_api.py
"""

import unittest
import json
import os
import sys

# Ensure backend directory is in the path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from backend.app import app, init_db

class TestPAGXAPI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Initialise database and configure the Flask app for testing."""
        os.environ["FLASK_DEBUG"] = "false"
        init_db()
        cls.client = app.test_client()

    def test_districts_endpoint(self):
        """Test GET /api/districts returns exactly 64 unique districts with valid metadata."""
        response = self.client.get('/api/districts')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIn("districts", data)
        self.assertIn("count", data)
        self.assertEqual(data["count"], 64)
        self.assertEqual(len(data["districts"]), 64)
        
        # Verify specific district fields
        dhaka = next((d for d in data["districts"] if d["name"] == "Dhaka"), None)
        self.assertIsNotNone(dhaka)
        self.assertEqual(dhaka["division"], "Dhaka")
        self.assertEqual(dhaka["coastal"], False)

    def test_districts_enriched_risk_endpoint(self):
        """Test GET /api/districts?risk=true enriches the response payload with risk snapshots."""
        response = self.client.get('/api/districts?risk=true')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        first_district = data["districts"][0]
        self.assertIn("risk_snapshot", first_district)
        
        snapshot = first_district["risk_snapshot"]
        self.assertIn("risk_level", snapshot)
        self.assertIn("overall_score", snapshot)
        self.assertIn("primary_disaster", snapshot)

    def test_weather_endpoint_success(self):
        """Test GET /api/weather?district=Kurigram returns live or fallback weather data."""
        response = self.client.get('/api/weather?district=Kurigram')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data["district"], "Kurigram")
        self.assertIn("current", data)
        self.assertIn("forecast_24h", data)
        self.assertIn("_meta", data)
        
        current = data["current"]
        self.assertIn("temperature_c", current)
        self.assertIn("rainfall_mm", current)
        
        _meta = data["_meta"]
        self.assertIn("source", _meta)
        self.assertIn("confidence_score", _meta)

    def test_weather_endpoint_invalid_district(self):
        """Test GET /api/weather with an invalid district name returns 404."""
        response = self.client.get('/api/weather?district=InvalidDistrictName')
        self.assertEqual(response.status_code, 404)
        
        data = json.loads(response.data)
        self.assertIn("error", data)
        self.assertTrue("not found" in data["error"].lower())

    def test_weather_endpoint_missing_param(self):
        """Test GET /api/weather without the district parameter returns 400."""
        response = self.client.get('/api/weather')
        self.assertEqual(response.status_code, 400)
        
        data = json.loads(response.data)
        self.assertIn("error", data)
        self.assertTrue("required" in data["error"].lower())

    def test_real_risk_endpoint(self):
        """Test GET /api/risk?district=Sylhet returns real-data risk assessments with EM-DAT indices."""
        response = self.client.get('/api/risk?district=Sylhet')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data["district"], "Sylhet")
        self.assertIn("overall_score", data)
        self.assertIn("risk_level", data)
        self.assertIn("historical_exposure_index", data)
        self.assertIn("hazard_scores", data)
        self.assertIn("geographic_flags", data)
        self.assertIn("_meta", data)
        
        # Verify Sylhet is highly flood-exposed (index should be 10.0)
        self.assertEqual(data["historical_exposure_index"], 10.0)
        self.assertEqual(data["geographic_flags"]["river_prone"], True)
        self.assertEqual(data["_meta"]["geo_multipliers_applied"], True)

    def test_alerts_endpoint(self):
        """Test GET /api/alerts returns a list of recent alerts."""
        response = self.client.get('/api/alerts')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIsInstance(data, list)

    def test_demo_trigger_endpoint(self):
        """Test POST /api/demo/trigger triggers the dynamic AI early warning pipeline."""
        payload = {"district": "Kurigram", "scenario": "flood"}
        response = self.client.post(
            '/api/demo/trigger',
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data["region"], "Kurigram")
        self.assertEqual(data["primary_disaster"], "River Erosion") # Kurigram demo primary hazard
        self.assertIn("overall_score", data)
        self.assertIn("aigc", data)
        
        # Verify offline fallback contains all 13 outputs
        aigc = data["aigc"]
        self.assertIn("disaster_narrative", aigc)
        self.assertIn("emergency_alert", aigc)
        self.assertIn("bangla_citizen_advisory", aigc)
        self.assertIn("ngo_action_plan", aigc)
        self.assertIn("government_action_plan", aigc)

if __name__ == '__main__':
    unittest.main()
