"""
Unit tests for text chunking.
"""

import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.chunking import TextChunker, RecursiveCharacterTextSplitter


class TestTextChunker:
    """Test cases for TextChunker class."""
    
    def test_short_text(self):
        """Test chunking of short text."""
        chunker = TextChunker(chunk_size=100, chunk_overlap=10)
        text = "This is a short text."
        
        chunks = chunker.chunk_text(text)
        
        assert len(chunks) == 1
        assert chunks[0] == text
    
    def test_long_text(self):
        """Test chunking of long text."""
        chunker = TextChunker(chunk_size=50, chunk_overlap=10)
        text = "a " * 100  # 200 characters
        
        chunks = chunker.chunk_text(text)
        
        assert len(chunks) > 1
        # Check overlap
        if len(chunks) > 1:
            # Some overlap should exist
            assert any(chunks[i][-10:] in chunks[i+1] for i in range(len(chunks)-1))
    
    def test_chunk_with_metadata(self):
        """Test chunking with metadata attachment."""
        chunker = TextChunker(chunk_size=50, chunk_overlap=10)
        text = "a " * 100
        metadata = {"product": "Credit Card", "id": "123"}
        
        chunks = chunker.chunk_with_metadata(text, metadata)
        
        assert len(chunks) > 0
        assert all('text' in chunk for chunk in chunks)
        assert all('product' in chunk for chunk in chunks)
        assert all(chunk['product'] == "Credit Card" for chunk in chunks)


class TestRecursiveCharacterTextSplitter:
    """Test cases for RecursiveCharacterTextSplitter."""
    
    def test_short_text(self):
        """Test splitting of short text."""
        splitter = RecursiveCharacterTextSplitter(chunk_size=100)
        text = "Short text"
        
        chunks = splitter.split_text(text)
        
        assert len(chunks) == 1
        assert chunks[0] == text
    
    def test_paragraph_splitting(self):
        """Test splitting on paragraph boundaries."""
        splitter = RecursiveCharacterTextSplitter(chunk_size=50)
        text = "Paragraph one.\n\nParagraph two.\n\nParagraph three."
        
        chunks = splitter.split_text(text)
        
        assert len(chunks) >= 1
