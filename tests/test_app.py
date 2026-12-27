
import unittest
from unittest.mock import patch

from app.app import app


class CloudOpsPlatformTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 201)

        data = response.get_json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["application"], "CloudOps Platform")

    def test_home_endpoint(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(data["status"], "running")
        self.assertEqual(data["project"], "CloudOps Platform")
        self.assertIn("hostname", data)
        self.assertIn("timestamp", data)

    def test_system_endpoint(self):
        response = self.client.get("/system")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertIn("cpu_usage_percent", data)
        self.assertIn("memory", data)
        self.assertIn("disk", data)

        self.assertIn("total_gb", data["memory"])
        self.assertIn("used_percent", data["memory"])

        self.assertIn("total_gb", data["disk"])
        self.assertIn("used_percent", data["disk"])

    def test_uptime_endpoint(self):
        response = self.client.get("/system/uptime")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["status"], "running")
        self.assertGreaterEqual(data["uptime_seconds"], 0)
        self.assertGreaterEqual(data["uptime_hours"], 0)

    @patch("app.app.socket.create_connection")
    @patch("app.app.socket.gethostbyname")
    def test_network_endpoint(self, mock_dns, mock_connection):
        mock_dns.return_value = "142.250.190.14"

        response = self.client.get("/network")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["dns_resolution"], "successful")
        self.assertEqual(data["internet_connectivity"], "available")
        self.assertIn("ip_address", data)

        mock_dns.assert_called_once()
        mock_connection.assert_called_once()


if __name__ == "__main__":
    unittest.main()
