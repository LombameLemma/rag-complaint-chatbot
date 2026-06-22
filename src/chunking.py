"""
Text chunking utilities for breaking long narratives into smaller segments.
"""

from typing import List, Dict, Any
import re


class TextChunker:
    """Handles text chunking for complaint narratives."""
    
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        Initialize text chunker.
        
        Args:
            chunk_size: Maximum characters per chunk
            chunk_overlap: Number of overlapping characters between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def chunk_text(self, text: str) -> List[str]:
        """
        Split text into overlapping chunks.
        
        Args:
            text: Input text to chunk
            
        Returns:
            List of text chunks
        """
        if not text or len(text) <= self.chunk_size:
            return [text] if text else []
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.chunk_size
            
            # Try to break at sentence boundary if possible
            if end < len(text):
                # Look for sentence endings near the chunk boundary
                boundary_text = text[start:end + 100]  # Look ahead a bit
                sentence_endings = [m.end() for m in re.finditer(r'[.!?]\s+', boundary_text)]
                
                if sentence_endings:
                    # Find the closest sentence ending to our target
                    closest = min(sentence_endings, 
                                 key=lambda x: abs(x - self.chunk_size))
                    if closest <= self.chunk_size + 50:  # Don't go too far
                        end = start + closest
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            # Move start position, accounting for overlap
            start = end - self.chunk_overlap
            
            # Ensure we're making progress
            if start >= len(text) - self.chunk_overlap:
                break
        
        return chunks
    
    def chunk_with_metadata(
        self, 
        text: str, 
        metadata: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Chunk text and attach metadata to each chunk.
        
        Args:
            text: Input text to chunk
            metadata: Metadata dictionary to attach to each chunk
            
        Returns:
            List of dictionaries with 'text' and metadata
        """
        chunks = self.chunk_text(text)
        
        result = []
        for idx, chunk in enumerate(chunks):
            chunk_data = {
                'text': chunk,
                'chunk_index': idx,
                'total_chunks': len(chunks),
                **metadata
            }
            result.append(chunk_data)
        
        return result


class RecursiveCharacterTextSplitter:
    """
    Alternative chunker using recursive splitting with multiple separators.
    Similar to LangChain's implementation.
    """
    
    def __init__(
        self, 
        chunk_size: int = 500, 
        chunk_overlap: int = 50,
        separators: List[str] = None
    ):
        """
        Initialize recursive text splitter.
        
        Args:
            chunk_size: Maximum characters per chunk
            chunk_overlap: Number of overlapping characters
            separators: List of separators to try (in order of preference)
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.separators = separators or ["\n\n", "\n", ". ", " ", ""]
    
    def split_text(self, text: str) -> List[str]:
        """
        Recursively split text using separators.
        
        Args:
            text: Input text
            
        Returns:
            List of text chunks
        """
        return self._split_text(text, self.separators)
    
    def _split_text(self, text: str, separators: List[str]) -> List[str]:
        """
        Internal recursive splitting logic.
        
        Args:
            text: Text to split
            separators: Remaining separators to try
            
        Returns:
            List of chunks
        """
        if not text:
            return []
        
        if len(text) <= self.chunk_size:
            return [text]
        
        # Try each separator
        separator = separators[0] if separators else ""
        
        if separator:
            splits = text.split(separator)
        else:
            splits = list(text)
        
        # Merge small splits and create chunks
        chunks = []
        current_chunk = []
        current_length = 0
        
        for split in splits:
            split_len = len(split)
            
            if current_length + split_len + len(separator) <= self.chunk_size:
                current_chunk.append(split)
                current_length += split_len + len(separator)
            else:
                # Save current chunk
                if current_chunk:
                    chunk_text = separator.join(current_chunk)
                    chunks.append(chunk_text)
                
                # If this split is still too large, recurse with next separator
                if split_len > self.chunk_size and len(separators) > 1:
                    sub_chunks = self._split_text(split, separators[1:])
                    chunks.extend(sub_chunks)
                    current_chunk = []
                    current_length = 0
                else:
                    current_chunk = [split]
                    current_length = split_len
        
        # Add final chunk
        if current_chunk:
            chunk_text = separator.join(current_chunk)
            chunks.append(chunk_text)
        
        # Add overlap between chunks
        return self._add_overlap(chunks)
    
    def _add_overlap(self, chunks: List[str]) -> List[str]:
        """
        Add overlap between consecutive chunks.
        
        Args:
            chunks: List of chunks without overlap
            
        Returns:
            List of chunks with overlap
        """
        if len(chunks) <= 1 or self.chunk_overlap == 0:
            return chunks
        
        overlapped = [chunks[0]]
        
        for i in range(1, len(chunks)):
            prev_chunk = chunks[i - 1]
            curr_chunk = chunks[i]
            
            # Take last chunk_overlap characters from previous chunk
            overlap = prev_chunk[-self.chunk_overlap:]
            
            # Prepend to current chunk
            overlapped.append(overlap + curr_chunk)
        
        return overlapped
