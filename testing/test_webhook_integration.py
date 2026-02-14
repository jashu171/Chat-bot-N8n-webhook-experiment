"""
Integration test for webhook client with a real HTTP endpoint.
"""

import unittest
from chatbot_modules.utils.webhook_client import WebhookClient


class TestWebhookIntegration(unittest.TestCase):
    """Integration tests for WebhookClient with real endpoints."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.client = WebhookClient(timeout=10)
    
    def tearDown(self):
        """Clean up after tests."""
        self.client.close()
    
    def test_real_http_get_request(self):
        """Test real HTTP GET request to httpbin.org."""
        # Using httpbin.org as a reliable test endpoint
        url = "https://httpbin.org/json"
        
        result = self.client.call_webhook(url, "GET")
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["status_code"], 200)
        self.assertIn("data", result)
        self.assertIsInstance(result["data"], dict)
        self.assertIn("processing_time", result)
        self.assertGreater(result["processing_time"], 0)
    
    def test_real_http_post_request(self):
        """Test real HTTP POST request to httpbin.org."""
        url = "https://httpbin.org/post"
        test_data = {"test": "data", "number": 42}
        
        result = self.client.call_webhook(url, "POST", data=test_data)
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["status_code"], 200)
        self.assertIn("data", result)
        self.assertIsInstance(result["data"], dict)
        # httpbin.org echoes back the JSON data we sent
        self.assertIn("json", result["data"])
        self.assertEqual(result["data"]["json"], test_data)
    
    def test_real_http_404_error(self):
        """Test real HTTP 404 error."""
        url = "https://httpbin.org/status/404"
        
        result = self.client.call_webhook(url, "GET")
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["status_code"], 404)
        self.assertEqual(result["error_code"], "HTTP_ERROR")
        self.assertIn("404", result["error"])
    
    def test_real_connection_error(self):
        """Test connection error with invalid domain."""
        url = "https://this-domain-does-not-exist-12345.com/webhook"
        
        result = self.client.call_webhook(url, "GET")
        
        self.assertEqual(result["status"], "error")
        # Could be CONNECTION_ERROR or REQUEST_ERROR depending on DNS resolution
        self.assertIn(result["error_code"], ["CONNECTION_ERROR", "REQUEST_ERROR"])


if __name__ == '__main__':
    unittest.main()