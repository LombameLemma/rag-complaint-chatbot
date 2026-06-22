"""
Data loading and preprocessing utilities for CFPB complaint dataset.
"""

import pandas as pd
import re
from typing import Optional, List
from pathlib import Path


class ComplaintDataLoader:
    """Handles loading and preprocessing of complaint data."""
    
    PRODUCT_CATEGORIES = [
        "Credit card",
        "Credit card or prepaid card",
        "Personal loan",
        "Savings account",
        "Money transfer"
    ]
    
    def __init__(self, data_path: str):
        """
        Initialize data loader.
        
        Args:
            data_path: Path to raw data file
        """
        self.data_path = Path(data_path)
        self.df: Optional[pd.DataFrame] = None
    
    def load_data(self) -> pd.DataFrame:
        """
        Load complaint data from CSV or parquet file.
        
        Returns:
            DataFrame with complaint data
        """
        if self.data_path.suffix == '.csv':
            self.df = pd.read_csv(self.data_path, low_memory=False)
        elif self.data_path.suffix == '.parquet':
            self.df = pd.read_parquet(self.data_path)
        else:
            raise ValueError(f"Unsupported file format: {self.data_path.suffix}")
        
        return self.df
    
    def filter_by_products(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Filter dataset for specified product categories.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Filtered DataFrame
        """
        # Filter for relevant products
        filtered = df[df['Product'].isin(self.PRODUCT_CATEGORIES)].copy()
        return filtered
    
    def remove_empty_narratives(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Remove records with empty consumer complaint narratives.
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with non-empty narratives
        """
        narrative_col = 'Consumer complaint narrative'
        df_clean = df[df[narrative_col].notna()].copy()
        df_clean = df_clean[df_clean[narrative_col].str.strip() != ''].copy()
        return df_clean
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize text.
        
        Args:
            text: Input text
            
        Returns:
            Cleaned text
        """
        if not isinstance(text, str):
            return ""
        
        # Lowercase
        text = text.lower()
        
        # Remove boilerplate phrases
        boilerplate_patterns = [
            r"i am writing to file a complaint",
            r"please see attached",
            r"xxxx",  # Redacted information
        ]
        for pattern in boilerplate_patterns:
            text = re.sub(pattern, "", text, flags=re.IGNORECASE)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^a-zA-Z0-9\s.,!?-]', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def preprocess(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply all preprocessing steps.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Preprocessed DataFrame
        """
        # Filter by products
        df = self.filter_by_products(df)
        
        # Remove empty narratives
        df = self.remove_empty_narratives(df)
        
        # Clean text narratives
        narrative_col = 'Consumer complaint narrative'
        df['cleaned_narrative'] = df[narrative_col].apply(self.clean_text)
        
        # Remove any rows where cleaned narrative is empty
        df = df[df['cleaned_narrative'].str.strip() != ''].copy()
        
        return df
    
    def create_stratified_sample(
        self, 
        df: pd.DataFrame, 
        n_samples: int = 10000,
        random_state: int = 42
    ) -> pd.DataFrame:
        """
        Create stratified sample across product categories.
        
        Args:
            df: Input DataFrame
            n_samples: Total number of samples to draw
            random_state: Random seed for reproducibility
            
        Returns:
            Stratified sample DataFrame
        """
        # Calculate proportional samples per category
        product_counts = df['Product'].value_counts()
        total = len(df)
        
        samples = []
        for product in product_counts.index:
            # Calculate proportion
            proportion = product_counts[product] / total
            n_product = int(n_samples * proportion)
            
            # Sample from this product
            product_df = df[df['Product'] == product]
            if len(product_df) > n_product:
                sampled = product_df.sample(n=n_product, random_state=random_state)
            else:
                sampled = product_df
            
            samples.append(sampled)
        
        return pd.concat(samples, ignore_index=True)
    
    def save_processed_data(self, df: pd.DataFrame, output_path: str):
        """
        Save processed data to CSV.
        
        Args:
            df: DataFrame to save
            output_path: Output file path
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"Saved processed data to {output_path}")


def get_data_statistics(df: pd.DataFrame) -> dict:
    """
    Calculate basic statistics about the dataset.
    
    Args:
        df: Input DataFrame
        
    Returns:
        Dictionary of statistics
    """
    narrative_col = 'Consumer complaint narrative'
    
    stats = {
        'total_complaints': len(df),
        'products': df['Product'].value_counts().to_dict(),
        'with_narrative': df[narrative_col].notna().sum(),
        'without_narrative': df[narrative_col].isna().sum(),
        'avg_narrative_length': df[narrative_col].str.split().str.len().mean(),
        'median_narrative_length': df[narrative_col].str.split().str.len().median(),
    }
    
    return stats
