"""
OpenSearch client module for managing cluster connections and operations.
"""

import os
from typing import Any, Dict, Optional

from opensearchpy import OpenSearch
from opensearchpy.exceptions import OpenSearchException


class OpenSearchClient:
    """Client for interacting with OpenSearch clusters."""

    def __init__(
        self,
        url: Optional[str] = None,
        secure: Optional[bool] = None,
        username: Optional[str] = None,
        password: Optional[str] = None,
        port: Optional[int] = None,
    ):
        """
        Initialize OpenSearch client with configuration from environment or parameters.

        Args:
            url: Base URL of OpenSearch cluster (default from URL env var)
            secure: Whether to use HTTPS (default from SECURE env var)
            username: Username for authentication (default from USERNAME env var)
            password: Password for authentication (default from PASSWORD env var)
            port: Port number (default from PORT env var)
        """
        self.url = url or os.getenv("URL", "http://localhost:9200")
        self.secure = (
            secure
            if secure is not None
            else os.getenv("SECURE", "false").lower() == "true"
        )
        self.username = username or os.getenv("USERNAME", "")
        self.password = password or os.getenv("PASSWORD", "")
        self.port = port or int(os.getenv("PORT", 9200))

        self.client: Optional[OpenSearch] = None
        self._connect()

    def _connect(self) -> None:
        """Establish connection to OpenSearch cluster."""
        try:
            # Parse the URL to extract host
            from urllib.parse import urlparse

            parsed_url = urlparse(self.url)
            host = parsed_url.hostname or "localhost"

            # Build connection parameters
            hosts = [{"host": host, "port": self.port}]

            connection_params: Dict[str, Any] = {
                "hosts": hosts,
                "verify_certs": False,
                "ssl_show_warn": False,
            }

            # Add authentication if provided
            if self.username and self.password:
                connection_params["basic_auth"] = (self.username, self.password)

            # Use HTTPS if secure is enabled
            if self.secure:
                connection_params["scheme"] = "https"

            self.client = OpenSearch(**connection_params)

            # Test the connection
            info = self.client.info()
            print(
                f"Connected to OpenSearch: {info.get('version', {}).get('number', 'unknown')}"
            )

        except Exception as e:
            raise RuntimeError(f"Failed to connect to OpenSearch: {str(e)}")

    def get_indices(self) -> Dict[str, Any]:
        """
        Get all indices in the cluster.

        Returns:
            Dictionary containing index information.

        Raises:
            RuntimeError: If unable to fetch indices.
        """
        if not self.client:
            raise RuntimeError("OpenSearch client not initialized")

        try:
            indices = self.client.indices.get_alias(index="*")
            return indices
        except OpenSearchException as e:
            raise RuntimeError(f"Failed to get indices: {str(e)}")

    def close(self) -> None:
        """Close the OpenSearch connection."""
        if self.client:
            self.client.close()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
