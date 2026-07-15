"""Pytest configuration and fixtures."""

import pytest


@pytest.fixture
def sample_password():
    """Provide a sample password for testing."""
    return "SecurePassword123!"


@pytest.fixture
def sample_service_data():
    """Provide sample service credentials for testing."""
    return {
        "service": "github",
        "username": "test_user",
        "password": "test_password_123"
    }
