"""
Unit tests for webhook client utility.
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import json
import time
import requests
from chatbot_modules.utils.webhook_client import WebhookClient


class TestWebhookClient(unittest.TestCase):
    """Test cases for WebhookClient class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.client = WebhookClient(timeout=10)
        self.test_url = "https://example.com/webhook"
        self.invalid_url = "not-a-url"
    
    def tearDown(self):
        """Clean up after tests."""
        self.client.close()
    
    def test_init_default_timeout(self):
        """Test WebhookClient initialization with default timeout."""
        client = WebhookClient()
        self.assertEqual(client.timeout, 30)
        client.close()
    
    def test_init_custom_timeout(self):
        """Test WebhookClient initialization with custom timeout."""
        client = WebhookClient(timeout=60)
        self.assertEqual(client.timeout, 60)
        client.close()
    
    def test_is_valid_url_valid_http(self):
        """Test URL validation with valid HTTP URL."""
        self.assertTrue(self.client._is_valid_url("http://example.com"))
    
    def test_is_valid_url_valid_https(self):
        """Test URL validation with valid HTTPS URL."""
        self.assertTrue(self.client._is_valid_url("https://example.com/path"))
    
    def test_is_valid_url_invalid(self):
        """Test URL validation with invalid URL."""
        self.assertFalse(self.client._is_valid_url("not-a-url"))
        self.assertFalse(self.client._is_valid_url("ftp://example.com"))
        self.assertFalse(self.client._is_valid_url(""))
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_get_success_json(self, mock_get):
        """Test successful GET request with JSON response."""
        # Mock response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"message": "success", "data": [1, 2, 3]}
        mock_get.return_value = mock_response
        
        result = self.client.call_webhook(self.test_url, "GET")
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["data"], {"message": "success", "data": [1, 2, 3]})
        self.assertEqual(result["status_code"], 200)
        self.assertEqual(result["webhook_url"], self.test_url)
        self.assertIn("processing_time", result)
        
        # Verify the request was made correctly
        mock_get.assert_called_once()
        args, kwargs = mock_get.call_args
        self.assertEqual(args[0], self.test_url)
        self.assertEqual(kwargs["timeout"], 10)
        self.assertIn("User-Agent", kwargs["headers"])
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_get_success_text(self, mock_get):
        """Test successful GET request with text response."""
        # Mock response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.side_effect = json.JSONDecodeError("msg", "doc", 0)
        mock_response.text = "plain text response"
        mock_get.return_value = mock_response
        
        result = self.client.call_webhook(self.test_url, "GET")
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["data"], "plain text response")
        self.assertEqual(result["status_code"], 200)
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.post')
    def test_call_webhook_post_success(self, mock_post):
        """Test successful POST request."""
        # Mock response
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": 123, "created": True}
        mock_post.return_value = mock_response
        
        test_data = {"name": "test", "value": 42}
        result = self.client.call_webhook(self.test_url, "POST", data=test_data)
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["data"], {"id": 123, "created": True})
        self.assertEqual(result["status_code"], 201)
        
        # Verify the request was made correctly
        mock_post.assert_called_once()
        args, kwargs = mock_post.call_args
        self.assertEqual(args[0], self.test_url)
        self.assertEqual(kwargs["json"], test_data)
        self.assertEqual(kwargs["timeout"], 10)
        self.assertIn("Content-Type", kwargs["headers"])
        self.assertEqual(kwargs["headers"]["Content-Type"], "application/json")
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_get_with_params(self, mock_get):
        """Test GET request with parameters."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"result": "ok"}
        mock_get.return_value = mock_response
        
        params = {"key": "value", "count": 5}
        result = self.client.call_webhook(self.test_url, "GET", data=params)
        
        self.assertEqual(result["status"], "success")
        
        # Verify params were passed correctly
        args, kwargs = mock_get.call_args
        self.assertEqual(kwargs["params"], params)
    
    def test_call_webhook_invalid_url(self):
        """Test webhook call with invalid URL."""
        result = self.client.call_webhook(self.invalid_url)
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error_code"], "INVALID_URL")
        self.assertIn("Invalid webhook URL", result["error"])
        self.assertEqual(result["webhook_url"], self.invalid_url)
    
    def test_call_webhook_invalid_method(self):
        """Test webhook call with invalid HTTP method."""
        result = self.client.call_webhook(self.test_url, "DELETE")
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error_code"], "INVALID_METHOD")
        self.assertIn("Unsupported HTTP method", result["error"])
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_http_error(self, mock_get):
        """Test webhook call with HTTP error response."""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.reason = "Not Found"
        mock_response.json.return_value = {"message": "Resource not found"}
        mock_get.return_value = mock_response
        
        result = self.client.call_webhook(self.test_url)
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error_code"], "HTTP_ERROR")
        self.assertEqual(result["status_code"], 404)
        self.assertIn("HTTP 404", result["error"])
        self.assertIn("Resource not found", result["error"])
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_timeout(self, mock_get):
        """Test webhook call timeout."""
        mock_get.side_effect = requests.exceptions.Timeout()
        
        result = self.client.call_webhook(self.test_url)
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error_code"], "WEBHOOK_TIMEOUT")
        self.assertIn("timed out", result["error"])
        self.assertIn("10 seconds", result["error"])
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_connection_error(self, mock_get):
        """Test webhook call connection error."""
        mock_get.side_effect = requests.exceptions.ConnectionError()
        
        result = self.client.call_webhook(self.test_url)
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error_code"], "CONNECTION_ERROR")
        self.assertIn("Failed to connect", result["error"])
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_request_exception(self, mock_get):
        """Test webhook call with general request exception."""
        mock_get.side_effect = requests.exceptions.RequestException("Custom error")
        
        result = self.client.call_webhook(self.test_url)
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error_code"], "REQUEST_ERROR")
        self.assertIn("Request failed", result["error"])
        self.assertIn("Custom error", result["error"])
    
    @patch('chatbot_modules.utils.webhook_client.requests.Session.get')
    def test_call_webhook_unexpected_error(self, mock_get):
        """Test webhook call with unexpected error."""
        mock_get.side_effect = ValueError("Unexpected error")
        
        result = self.client.call_webhook(self.test_url)
        
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error_code"], "UNKNOWN_ERROR")
        self.assertIn("Unexpected error", result["error"])
    
    def test_call_webhook_custom_headers(self):
        """Test webhook call with custom headers."""
        with patch('chatbot_modules.utils.webhook_client.requests.Session.get') as mock_get:
            mock_response = Mock()
            mock_response.status_code = 200
            mock_response.json.return_value = {"success": True}
            mock_get.return_value = mock_response
            
            custom_headers = {"Authorization": "Bearer token123", "X-Custom": "value"}
            result = self.client.call_webhook(self.test_url, headers=custom_headers)
            
            self.assertEqual(result["status"], "success")
            
            # Verify custom headers were included
            args, kwargs = mock_get.call_args
            headers = kwargs["headers"]
            self.assertIn("Authorization", headers)
            self.assertIn("X-Custom", headers)
            self.assertEqual(headers["Authorization"], "Bearer token123")
            self.assertEqual(headers["X-Custom"], "value")
            # Default headers should still be present
            self.assertIn("User-Agent", headers)
    
    def test_context_manager(self):
        """Test WebhookClient as context manager."""
        with patch.object(WebhookClient, 'close') as mock_close:
            with WebhookClient() as client:
                self.assertIsInstance(client, WebhookClient)
            mock_close.assert_called_once()
    
    @patch('chatbot_modules.utils.webhook_client.time.time')
    def test_processing_time_calculation(self, mock_time):
        """Test that processing time is calculated correctly."""
        # Mock time to return specific values
        mock_time.side_effect = [1000.0, 1002.5]  # 2.5 seconds difference
        
        with patch('chatbot_modules.utils.webhook_client.requests.Session.get') as mock_get:
            mock_response = Mock()
            mock_response.status_code = 200
            mock_response.json.return_value = {"data": "test"}
            mock_get.return_value = mock_response
            
            result = self.client.call_webhook(self.test_url)
            
            self.assertEqual(result["processing_time"], 2.5)


if __name__ == '__main__':
    unittest.main()