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

    def create_index(
        self, index_name: str, mappings: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Create a new index in the cluster.

        Args:
            index_name: Name of the index to create
            mappings: Optional mappings for the index

        Returns:
            Dictionary containing creation response.

        Raises:
            RuntimeError: If unable to create index.
        """
        if not self.client:
            raise RuntimeError("OpenSearch client not initialized")

        try:
            body = {}
            if mappings:
                body["mappings"] = mappings

            response = self.client.indices.create(index=index_name, body=body)
            return response
        except OpenSearchException as e:
            raise RuntimeError(f"Failed to create index '{index_name}': {str(e)}")

    def insert_document(
        self, index_name: str, document: Dict[str, Any], doc_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Insert a document into an index.

        Args:
            index_name: Name of the index
            document: Document data to insert
            doc_id: Optional document ID (auto-generated if not provided)

        Returns:
            Dictionary containing insert response.

        Raises:
            RuntimeError: If unable to insert document.
        """
        if not self.client:
            raise RuntimeError("OpenSearch client not initialized")

        try:
            if doc_id:
                response = self.client.index(index=index_name, id=doc_id, body=document)
            else:
                response = self.client.index(index=index_name, body=document)
            return response
        except OpenSearchException as e:
            raise RuntimeError(
                f"Failed to insert document into '{index_name}': {str(e)}"
            )

    def get_document(self, index_name: str, doc_id: str) -> Dict[str, Any]:
        """
        Get a document by ID from an index.

        Args:
            index_name: Name of the index
            doc_id: Document ID to retrieve

        Returns:
            Dictionary containing the document.

        Raises:
            RuntimeError: If unable to get document.
        """
        if not self.client:
            raise RuntimeError("OpenSearch client not initialized")

        try:
            response = self.client.get(index=index_name, id=doc_id)
            return response
        except OpenSearchException as e:
            raise RuntimeError(
                f"Failed to get document '{doc_id}' from '{index_name}': {str(e)}"
            )

    def search_documents(
        self, index_name: str, query: Optional[Dict[str, Any]] = None, size: int = 10
    ) -> Dict[str, Any]:
        """
        Search for documents in an index.

        Args:
            index_name: Name of the index
            query: Optional search query (match_all if not provided)
            size: Number of results to return

        Returns:
            Dictionary containing search results.

        Raises:
            RuntimeError: If unable to search documents.
        """
        if not self.client:
            raise RuntimeError("OpenSearch client not initialized")

        try:
            body = {"query": query or {"match_all": {}}, "size": size}
            response = self.client.search(index=index_name, body=body)
            return response
        except OpenSearchException as e:
            raise RuntimeError(
                f"Failed to search documents in '{index_name}': {str(e)}"
            )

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
