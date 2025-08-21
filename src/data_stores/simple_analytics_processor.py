"""
Fallback Analytics Processor - Works without ML dependencies
"""

import logging
import pandas as pd
from typing import Dict, Any, List, Optional
import json
import ast
import sys
from io import StringIO
from contextlib import redirect_stdout, redirect_stderr

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleAnalyticsProcessor:
    """
    Simple analytics processor that works without heavy ML dependencies
    """
    
    def __init__(self, api_key: str = None):
        self.df = None
        self.is_loaded = False
        self.api_key = api_key
        
    def load_data(self, df: pd.DataFrame) -> bool:
        """Load the analytical dataset"""
        try:
            if df is None or df.empty:
                logger.error("❌ No data provided to analytics processor")
                return False
                
            self.df = df.copy()
            self.is_loaded = True
            logger.info(f"✅ Analytics processor loaded with {len(self.df)} rows")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to load analytics data: {e}")
            return False
    
    def generate_simple_code(self, question: str) -> str:
        """Generate simple Pandas code based on patterns"""
        question_lower = question.lower()
        
        # Common patterns
        if 'total' in question_lower and 'revenue' in question_lower:
            if 'country' in question_lower:
                return "result = df.groupby('country')['revenue'].sum().reset_index()"
            elif 'segment' in question_lower:
                return "result = df.groupby('segment')['revenue'].sum().reset_index()"
            else:
                return "result = pd.DataFrame({'total_revenue': [df['revenue'].sum()]})"
                
        elif 'average' in question_lower and 'price' in question_lower:
            if 'segment' in question_lower:
                return "result = df.groupby('segment')['price'].mean().reset_index()"
            elif 'country' in question_lower:
                return "result = df.groupby('country')['price'].mean().reset_index()"
            else:
                return "result = pd.DataFrame({'average_price': [df['price'].mean()]})"
                
        elif 'count' in question_lower:
            if 'segment' in question_lower:
                return "result = df.groupby('segment').size().reset_index(name='count')"
            elif 'country' in question_lower:
                return "result = df.groupby('country').size().reset_index(name='count')"
            else:
                return "result = pd.DataFrame({'total_count': [len(df)]})"
                
        elif 'sales' in question_lower and 'volume' in question_lower:
            if 'total' in question_lower:
                return "result = pd.DataFrame({'total_sales_volume': [df['sales_volume'].sum()]})"
            elif 'average' in question_lower:
                return "result = pd.DataFrame({'average_sales_volume': [df['sales_volume'].mean()]})"
            elif 'country' in question_lower:
                return "result = df.groupby('country')['sales_volume'].sum().reset_index()"
                
        # Default: show basic info
        return "result = df.describe()"
    
    def execute_code_safely(self, code: str) -> Dict[str, Any]:
        """Execute Pandas code safely"""
        try:
            # Create safe environment
            safe_globals = {
                'pd': pd,
                'df': self.df,
                'len': len,
                'sum': sum,
                'max': max,
                'min': min,
                'abs': abs
            }
            
            # Capture output
            old_stdout = sys.stdout
            old_stderr = sys.stderr
            captured_output = StringIO()
            captured_errors = StringIO()
            
            try:
                sys.stdout = captured_output
                sys.stderr = captured_errors
                
                # Execute the code
                exec(code, safe_globals)
                result = safe_globals.get('result', None)
                
                return {
                    "success": True,
                    "result": result,
                    "output": captured_output.getvalue(),
                    "errors": captured_errors.getvalue()
                }
                
            finally:
                sys.stdout = old_stdout
                sys.stderr = old_stderr
                
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "result": None
            }
    
    def process_analytics_query(self, question: str) -> Dict[str, Any]:
        """Process analytics query with fallback method"""
        if not self.is_loaded:
            return {
                "error": "Analytics processor not loaded",
                "answer": "Please initialize the data stores first",
                "question": question,
                "query_type": "analytics"
            }
        
        # Generate code
        code = self.generate_simple_code(question)
        logger.info(f"Generated code: {code}")
        
        # Execute code
        execution_result = self.execute_code_safely(code)
        
        if not execution_result["success"]:
            return {
                "error": execution_result.get("error", "Code execution failed"),
                "answer": f"I couldn't process the analytics query: {question}",
                "question": question,
                "query_type": "analytics",
                "generated_code": code
            }
        
        # Format result
        result = execution_result["result"]
        
        if isinstance(result, pd.DataFrame):
            if len(result) <= 10:  # Small result - show all
                result_dict = result.to_dict('records')
                answer = f"Here are the results for '{question}':\n\n"
                for i, row in enumerate(result_dict, 1):
                    answer += f"{i}. " + ", ".join([f"{k}: {v}" for k, v in row.items()]) + "\n"
            else:  # Large result - show summary
                answer = f"Results for '{question}':\n\n"
                answer += f"Total rows: {len(result)}\n"
                answer += f"Columns: {list(result.columns)}\n"
                answer += f"Sample (first 5 rows):\n{result.head().to_string()}"
                result_dict = result.head().to_dict('records')
        else:
            result_dict = {"value": str(result)}
            answer = f"Result for '{question}': {result}"
        
        return {
            "answer": answer,
            "question": question,
            "query_type": "analytics",
            "data": result_dict,
            "generated_code": code,
            "execution_output": execution_result.get("output", ""),
            "method": "pattern_matching"
        }
    
    def get_dataset_info(self) -> Dict[str, Any]:
        """Get information about the loaded dataset"""
        if not self.is_loaded:
            return {"error": "Not loaded"}
            
        return {
            "rows": len(self.df),
            "columns": list(self.df.columns),
            "is_loaded": self.is_loaded,
            "method": "pattern_matching", 
            "ml_dependencies": False
        }

# Create global instance
analytics_processor = SimpleAnalyticsProcessor()
