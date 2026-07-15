"""Tests for core password manager functionality."""

import pytest
from passguard.core import PasswordManager


@pytest.fixture
def manager():
    """Create a password manager instance for testing."""
    return PasswordManager("test_master_password")


def test_password_manager_init(manager):
    """Test password manager initialization."""
    assert manager.master_password == "test_master_password"


def test_store_password(manager):
    """Test storing a password."""
    # TODO: Implement test
    pass


def test_retrieve_password(manager):
    """Test retrieving a password."""
    # TODO: Implement test
    pass
