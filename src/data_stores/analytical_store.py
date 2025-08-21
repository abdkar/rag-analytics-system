"""
Analytical Store for Structured Data (products.csv)

This module handles loading, processing, and querying structured CSV data
using Pandas DataFrames for fast analytical operations.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Any, Optional
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AnalyticalStore:
    """
    Handles structured data storage and analytical queries for products.csv
    Uses Pandas DataFrame as an in-memory analytical store.
    """
    
    def __init__(self, csv_path: str = None):
        """
        Initialize the analytical store.
        
        Args:
            csv_path (str): Path to the products.csv file
        """
        self.df = None
        self.csv_path = csv_path or "data/products.csv"
        self.is_loaded = False
        
    def load_data(self) -> bool:
        """
        Load products.csv data into Pandas DataFrame.
        
        Returns:
            bool: True if data loaded successfully, False otherwise
        """
        try:
            # Convert relative path to absolute
            csv_file = Path(self.csv_path)
            if not csv_file.is_absolute():
                csv_file = Path(__file__).parent.parent.parent / csv_file
            
            logger.info(f"Loading data from: {csv_file}")
            
            # Load CSV with appropriate data types
            self.df = pd.read_csv(csv_file)
            
            # Data type optimization
            self.df['product_id'] = self.df['product_id'].astype('int32')
            self.df['price'] = self.df['price'].astype('float64')
            self.df['stock_quantity'] = self.df['stock_quantity'].astype('int32')
            self.df['revenue'] = self.df['revenue'].astype('float64')
            self.df['sales_volume'] = self.df['sales_volume'].astype('int32')
            
            # Convert categorical columns for better performance
            categorical_cols = ['category', 'supplier', 'country', 'segment']
            for col in categorical_cols:
                if col in self.df.columns:
                    self.df[col] = self.df[col].astype('category')
            
            self.is_loaded = True
            logger.info(f"Successfully loaded {len(self.df)} products")
            logger.info(f"Columns: {list(self.df.columns)}")
            
            return True
            
        except FileNotFoundError:
            logger.error(f"CSV file not found: {csv_file}")
            return False
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            return False
    
    def get_summary_stats(self) -> Dict[str, Any]:
        """
        Get summary statistics of the dataset.
        
        Returns:
            Dict: Summary statistics including counts, totals, and breakdowns
        """
        if not self.is_loaded:
            return {"error": "Data not loaded"}
        
        stats = {
            "total_products": len(self.df),
            "total_revenue": float(self.df['revenue'].sum()),
            "total_sales_volume": int(self.df['sales_volume'].sum()),
            "average_price": float(self.df['price'].mean()),
            "categories": self.df['category'].value_counts().to_dict(),
            "countries": self.df['country'].value_counts().to_dict(),
            "segments": self.df['segment'].value_counts().to_dict(),
            "suppliers": self.df['supplier'].value_counts().to_dict()
        }
        
        return stats
    
    def query_by_filters(self, filters: Dict[str, Any]) -> pd.DataFrame:
        """
        Query data with filters.
        
        Args:
            filters (Dict): Dictionary of column:value filters
            
        Returns:
            pd.DataFrame: Filtered results
        """
        if not self.is_loaded:
            return pd.DataFrame()
        
        result_df = self.df.copy()
        
        for column, value in filters.items():
            if column in result_df.columns:
                if isinstance(value, list):
                    result_df = result_df[result_df[column].isin(value)]
                else:
                    result_df = result_df[result_df[column] == value]
        
        return result_df
    
    def calculate_aggregations(self, group_by: List[str], 
                             metrics: List[str] = None) -> Dict[str, Any]:
        """
        Calculate aggregated metrics grouped by specified columns.
        
        Args:
            group_by (List[str]): Columns to group by
            metrics (List[str]): Metrics to calculate (default: revenue, sales_volume)
            
        Returns:
            Dict: Aggregated results
        """
        if not self.is_loaded:
            return {"error": "Data not loaded"}
        
        if metrics is None:
            metrics = ['revenue', 'sales_volume', 'price']
        
        try:
            # Perform aggregation
            agg_funcs = {
                'revenue': ['sum', 'mean'],
                'sales_volume': ['sum', 'mean'],
                'price': ['mean', 'min', 'max'],
                'stock_quantity': ['sum', 'mean']
            }
            
            # Filter to only requested metrics that exist in data
            available_metrics = {k: v for k, v in agg_funcs.items() 
                               if k in self.df.columns and k in metrics}
            
            grouped = self.df.groupby(group_by).agg(available_metrics)
            
            # Flatten column names
            grouped.columns = ['_'.join(col).strip() for col in grouped.columns]
            
            # Convert to dictionary for JSON serialization
            result = grouped.round(2).to_dict('index')
            
            return {
                "group_by": group_by,
                "metrics": list(available_metrics.keys()),
                "results": result,
                "total_groups": len(result)
            }
            
        except Exception as e:
            logger.error(f"Error in aggregation: {str(e)}")
            return {"error": str(e)}
    
    def detect_analytics_keywords(self, query: str) -> bool:
        """
        Detect if a query contains analytics-related keywords.
        
        Args:
            query (str): The query string to analyze
            
        Returns:
            bool: True if analytics keywords found
        """
        analytics_keywords = [
            'total', 'sum', 'average', 'mean', 'count', 
            'group by', 'revenue', 'sales', 'turnover',
            'segment', 'country', 'category', 'supplier',
            'statistics', 'aggregat', 'breakdown'
        ]
        
        query_lower = query.lower()
        return any(keyword in query_lower for keyword in analytics_keywords)
    
    def search_products(self, search_term: str) -> pd.DataFrame:
        """
        Search products by name or category.
        
        Args:
            search_term (str): Term to search for
            
        Returns:
            pd.DataFrame: Matching products
        """
        if not self.is_loaded:
            return pd.DataFrame()
        
        search_lower = search_term.lower()
        
        # Search in product name and category
        mask = (
            self.df['product_name'].str.lower().str.contains(search_lower, na=False) |
            self.df['category'].str.lower().str.contains(search_lower, na=False)
        )
        
        return self.df[mask]
    
    def get_data_info(self) -> Dict[str, Any]:
        """
        Get information about the loaded dataset.
        
        Returns:
            Dict: Dataset information
        """
        if not self.is_loaded:
            return {"error": "Data not loaded"}
        
        return {
            "shape": self.df.shape,
            "columns": list(self.df.columns),
            "dtypes": self.df.dtypes.astype(str).to_dict(),
            "memory_usage": self.df.memory_usage(deep=True).sum(),
            "null_counts": self.df.isnull().sum().to_dict()
        }

# Initialize global instance
analytical_store = AnalyticalStore()
