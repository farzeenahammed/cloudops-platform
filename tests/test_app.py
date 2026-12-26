import unittest

from app.app import app


class CloudOpsPlatformTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["application"], "CloudOps Platform")

    def test_home_endpoint(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(data["status"], "running")
        self.assertEqual(data["project"], "CloudOps Platform")


if __name__ == "__main__":
    unittest.main()
