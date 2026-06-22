"""
Unit tests for data loading and preprocessing.
"""

import pytest
import pandas as pd
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_loader import ComplaintDataLoader, get_data_statistics


class TestComplaintDataLoader:
    """Test cases for ComplaintDataLoader class."""
    
    def test_clean_text(self):
        """Test text cleaning function."""
        loader = ComplaintDataLoader("dummy.csv")
        
        # Test basic cleaning
        text = "I AM WRITING TO FILE A COMPLAINT about my credit card XXXX"
        cleaned = loader.clean_text(text)
        
        assert "i am writing to file a complaint" not in cleaned.lower()
        assert "credit card" in cleaned.lower()
    
    def test_clean_text_special_chars(self):
        """Test removal of special characters."""
        loader = ComplaintDataLoader("dummy.csv")
        
        text = "This has @#$% special chars!"
        cleaned = loader.clean_text(text)
        
        # Should keep basic punctuation
        assert "!" in cleaned or cleaned.endswith("chars")
        # Should remove most special chars
        assert "@" not in cleaned
        assert "#" not in cleaned
    
    def test_product_filter(self):
        """Test filtering by product categories."""
        loader = ComplaintDataLoader("dummy.csv")
        
        # Create test data
        df = pd.DataFrame({
            'Product': ['Credit card', 'Mortgage', 'Personal loan', 'Auto loan'],
            'Consumer complaint narrative': ['text1', 'text2', 'text3', 'text4']
        })
        
        filtered = loader.filter_by_products(df)
        
        # Should keep Credit card and Personal loan
        assert len(filtered) == 2
        assert 'Mortgage' not in filtered['Product'].values
    
    def test_remove_empty_narratives(self):
        """Test removal of empty narratives."""
        loader = ComplaintDataLoader("dummy.csv")
        
        # Create test data
        df = pd.DataFrame({
            'Consumer complaint narrative': ['Valid text', None, '', '  ', 'Another valid']
        })
        
        cleaned = loader.remove_empty_narratives(df)
        
        # Should keep only 2 valid entries
        assert len(cleaned) == 2
