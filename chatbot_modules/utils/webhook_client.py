"""
Webhook client utility for making HTTP requests to external webhook endpoints.
Supports GET and POST methods with timeout and error management.
"""

import requests
import json
import time
from typing import Dict, Any, Optional, Union
from urllib.parse import urlparse


class WebhookClient:
    """Client for making HTTP requests to webhook endpoints."""
    
    def __init__(self, timeout: int = 30):
        """
        Initialize webhook client.
        
        Args:
            timeout: Request timeout in seconds (default: 30)
        """
        self.timeout = timeout
        self.session = requests.Session()
    
    def call_webhook(
        self, 
        url: str, 
        method: str = "GET", 
        data: Optional[Dict[str, Any]] = None, 
        headers: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Make HTTP request to webhook endpoint.
        
        Args:
            url: Webhook URL to call
            method: HTTP method (GET or POST)
            data: Optional data to send with request
            headers: Optional headers to include
            
        Returns:
            Dictionary containing:
            - status: "success" or "error"
            - data: Response data (if successful)
            - status_code: HTTP status code
            - error: Error message (if failed)
            - processing_time: Time taken for request
            - webhook_url: Original webhook URL
        """
        start_time = time.time()
        
        # Validate URL
        if not self._is_valid_url(url):
            return {
                "status": "error",
                "error": "Invalid webhook URL provided",
                "error_code": "INVALID_URL",
                "webhook_url": url,
                "processing_time": 0
            }
        
        # Validate method
        method = method.upper()
        if method not in ["GET", "POST"]:
            return {
                "status": "error",
                "error": f"Unsupported HTTP method: {method}",
                "error_code": "INVALID_METHOD",
                "webhook_url": url,
                "processing_time": 0
            }
        
        # Prepare headers
        request_headers = {
            "User-Agent": "Getsta-AI-Chatbot/1.0",
            "Accept": "application/json, text/plain, */*"
        }
        if headers:
            request_headers.update(headers)
        
        try:
            # Make the request
            if method == "GET":
                response = self.session.get(
                    url, 
                    headers=request_headers, 
                    timeout=self.timeout,
                    params=data if data else None
                )
            else:  # POST
                # Set content type for POST requests
                if data and "Content-Type" not in request_headers:
                    request_headers["Content-Type"] = "application/json"
                
                response = self.session.post(
                    url, 
                    headers=request_headers, 
                    timeout=self.timeout,
                    json=data if data else None
                )
            
            processing_time = time.time() - start_time
            
            # Handle successful response
            if response.status_code >= 200 and response.status_code < 300:
                try:
                    # Try to parse as JSON
                    response_data = response.json()
                except (json.JSONDecodeError, ValueError):
                    # Fall back to text if not JSON
                    response_data = response.text
                
                return {
                    "status": "success",
                    "data": response_data,
                    "status_code": response.status_code,
                    "webhook_url": url,
                    "processing_time": processing_time
                }
            
            # Handle HTTP error responses
            else:
                error_message = f"HTTP {response.status_code}: {response.reason}"
                try:
                    error_data = response.json()
                    if isinstance(error_data, dict) and "message" in error_data:
                        error_message += f" - {error_data['message']}"
                except:
                    pass
                
                return {
                    "status": "error",
                    "error": error_message,
                    "error_code": "HTTP_ERROR",
                    "status_code": response.status_code,
                    "webhook_url": url,
                    "processing_time": processing_time
                }
        
        except requests.exceptions.Timeout:
            processing_time = time.time() - start_time
            return {
                "status": "error",
                "error": f"Webhook request timed out after {self.timeout} seconds",
                "error_code": "WEBHOOK_TIMEOUT",
                "webhook_url": url,
                "processing_time": processing_time
            }
        
        except requests.exceptions.ConnectionError:
            processing_time = time.time() - start_time
            return {
                "status": "error",
                "error": "Failed to connect to webhook endpoint",
                "error_code": "CONNECTION_ERROR",
                "webhook_url": url,
                "processing_time": processing_time
            }
        
        except requests.exceptions.RequestException as e:
            processing_time = time.time() - start_time
            return {
                "status": "error",
                "error": f"Request failed: {str(e)}",
                "error_code": "REQUEST_ERROR",
                "webhook_url": url,
                "processing_time": processing_time
            }
        
        except Exception as e:
            processing_time = time.time() - start_time
            return {
                "status": "error",
                "error": f"Unexpected error: {str(e)}",
                "error_code": "UNKNOWN_ERROR",
                "webhook_url": url,
                "processing_time": processing_time
            }
    
    def _is_valid_url(self, url: str) -> bool:
        """
        Validate if the provided URL is valid.
        
        Args:
            url: URL to validate
            
        Returns:
            True if URL is valid, False otherwise
        """
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc]) and result.scheme in ['http', 'https']
        except Exception:
            return False
    
    def close(self):
        """Close the session."""
        self.session.close()
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()