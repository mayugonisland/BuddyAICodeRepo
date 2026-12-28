# test_buddyaicoderepo.py
"""
Tests for BuddyAICodeRepo module.
"""

import unittest
from buddyaicoderepo import BuddyAICodeRepo

class TestBuddyAICodeRepo(unittest.TestCase):
    """Test cases for BuddyAICodeRepo class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BuddyAICodeRepo()
        self.assertIsInstance(instance, BuddyAICodeRepo)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BuddyAICodeRepo()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
