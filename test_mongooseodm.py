# test_mongooseodm.py
"""
Tests for mongooseodm module.
"""

import unittest
from mongooseodm import mongooseodm

class Testmongooseodm(unittest.TestCase):
    """Test cases for mongooseodm class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = mongooseodm()
        self.assertIsInstance(instance, mongooseodm)
        
    def test_run_method(self):
        """Test the run method."""
        instance = mongooseodm()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
