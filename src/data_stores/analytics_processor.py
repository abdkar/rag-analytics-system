"""
Analytics Query Processor - The Data Analyst 📊

This module handles analytical queries by:
1. Converting natural language to executable Pandas code
2. Safely executing code against the product dataset  
3. Formatting results into structured JSON responses
"""

import logging
import pandas as pd
from typing import Dict, Any, List, Optional
import google.generativeai as genai
import json
import ast
import sys
from io import StringIO
from contextlib import redirect_stdout, redirect_stderr

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AnalyticsProcessor:
    """
    The Data Analyst: Converts natural language to executable analytics code
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize the analytics processor.
        
        Args:
            api_key (str): Google Gemini API key
        """
        self.df = None
        self.is_loaded = False
        
        # Initialize Gemini API
        if api_key:
            genai.configure(api_key=api_key)
            self.llm_model = genai.GenerativeModel('gemini-pro')
        else:
            logger.warning("No Gemini API key provided - using rule-based code generation")
            self.llm_model = None
    
    def load_data(self, df: pd.DataFrame) -> bool:
        """
        Load the analytical dataset.
        
        Args:
            df (pd.DataFrame): The products dataframe
            
        Returns:
            bool: True if successful
        """
        try:
            self.df = df.copy()
            self.is_loaded = True
            logger.info(f"Analytics processor loaded with {len(self.df)} records")
            return True
        except Exception as e:
            logger.error(f"Error loading analytics data: {str(e)}")
            return False
    
    def generate_pandas_code(self, question: str) -> str:
        """
        Convert natural language question to Pandas code.
        
        Args:
            question (str): User's analytical question
            
        Returns:
            str: Generated Pandas code
        """
        # Get column information
        columns_info = list(self.df.columns) if self.is_loaded else [
            'product_id', 'product_name', 'category', 'price', 'stock_quantity', 
            'supplier', 'revenue', 'sales_volume', 'country', 'segment'
        ]
        
        # Create prompt for code generation
        code_prompt = f"""You are an expert data analyst. Convert the following natural language question into a single line of Pandas code.

DATASET INFORMATION:
- DataFrame name: df
- Available columns: {columns_info}
- Sample data types: 
  * Numerical: price, stock_quantity, revenue, sales_volume, product_id
  * Categorical: product_name, category, supplier, country, segment

QUESTION: {question}

REQUIREMENTS:
1. Return ONLY the Pandas code, no explanations
2. Use .to_dict('records') to format output as list of dictionaries
3. Handle aggregations with appropriate groupby operations
4. Use proper filtering with boolean indexing
5. Round numerical results to 2 decimal places where appropriate

EXAMPLES:
- "Total revenue by country" → df.groupby('country')['revenue'].sum().round(2).to_dict()
- "Average price by segment" → df.groupby('segment')['price'].mean().round(2).to_dict()  
- "Products in Electronics category" → df[df['category'] == 'Electronics'].to_dict('records')

Generate the Pandas code:"""

        try:
            if self.llm_model:
                response = self.llm_model.generate_content(code_prompt)
                generated_code = response.text.strip()
                
                # Clean up the response to extract just the code
                lines = generated_code.split('\n')
                for line in lines:
                    line = line.strip()
                    if line.startswith('df') and ('.' in line):
                        return line
                
                # If no clear df line found, return the whole response cleaned
                return generated_code.replace('```python', '').replace('```', '').strip()
            else:
                # Fallback: Rule-based code generation
                return self._generate_code_fallback(question)
                
        except Exception as e:
            logger.error(f"Error generating code: {str(e)}")
            return self._generate_code_fallback(question)
    
    def _generate_code_fallback(self, question: str) -> str:
        """
        Fallback rule-based code generation.
        
        Args:
            question (str): User's question
            
        Returns:
            str: Generated Pandas code
        """
        question_lower = question.lower()
        
        # Top patterns (highest/largest values)
        if any(word in question_lower for word in ['top', 'highest', 'largest']) and 'revenue' in question_lower:
            # Extract number if present
            import re
            numbers = re.findall(r'\d+', question)
            n = int(numbers[0]) if numbers else 5
            return f"df.nlargest({n}, 'revenue')[['product_name', 'country', 'revenue']].to_dict('records')"
        elif any(word in question_lower for word in ['top', 'highest', 'largest']) and 'price' in question_lower:
            import re
            numbers = re.findall(r'\d+', question)
            n = int(numbers[0]) if numbers else 5
            return f"df.nlargest({n}, 'price')[['product_name', 'price', 'category']].to_dict('records')"
        elif any(word in question_lower for word in ['top', 'highest', 'largest']) and 'sales' in question_lower:
            import re
            numbers = re.findall(r'\d+', question)
            n = int(numbers[0]) if numbers else 5
            return f"df.nlargest({n}, 'sales_volume')[['product_name', 'sales_volume', 'country']].to_dict('records')"
        
        # Total/Sum patterns
        elif any(word in question_lower for word in ['total', 'sum']) and 'revenue' in question_lower:
            if 'country' in question_lower:
                return "df.groupby('country')['revenue'].sum().round(2).to_dict()"
            elif 'segment' in question_lower:
                return "df.groupby('segment')['revenue'].sum().round(2).to_dict()"
            elif 'category' in question_lower:
                return "df.groupby('category')['revenue'].sum().round(2).to_dict()"
            else:
                return "df['revenue'].sum().round(2)"
        
        # Average patterns  
        elif any(word in question_lower for word in ['average', 'mean']) and 'price' in question_lower:
            if 'segment' in question_lower:
                return "df.groupby('segment')['price'].mean().round(2).to_dict()"
            elif 'category' in question_lower:
                return "df.groupby('category')['price'].mean().round(2).to_dict()"
            else:
                return "df['price'].mean().round(2)"
        
        # Count patterns
        elif any(word in question_lower for word in ['count', 'number', 'how many']):
            if 'product' in question_lower:
                if 'country' in question_lower:
                    return "df.groupby('country').size().to_dict()"
                elif 'category' in question_lower:
                    return "df.groupby('category').size().to_dict()"
                else:
                    return "len(df)"
        
        # Filter patterns
        elif any(category in question_lower for category in ['electronics', 'furniture', 'appliances']):
            category = next(cat for cat in ['Electronics', 'Furniture', 'Appliances'] 
                          if cat.lower() in question_lower)
            return f"df[df['category'] == '{category}'].to_dict('records')"
        
        # Default aggregation
        else:
            return "df.describe().to_dict()"
    
    def execute_code_safely(self, code: str) -> Dict[str, Any]:
        """
        Safely execute the generated Pandas code.
        
        Args:
            code (str): Pandas code to execute
            
        Returns:
            Dict: Execution results with data and metadata
        """
        if not self.is_loaded:
            return {
                "error": "Dataset not loaded",
                "code": code,
                "results": []
            }
        
        try:
            # Security check: only allow safe pandas operations
            if not self._is_code_safe(code):
                return {
                    "error": "Code contains potentially unsafe operations",
                    "code": code,
                    "results": []
                }
            
            # Prepare execution environment
            namespace = {
                'df': self.df,
                'pd': pd,
                '__builtins__': {}  # Restrict built-in functions
            }
            
            # Capture output
            stdout_capture = StringIO()
            stderr_capture = StringIO()
            
            try:
                with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                    # Execute the code
                    result = eval(code, namespace)
                
                # Format the result
                formatted_result = self._format_result(result)
                
                return {
                    "query_generated": code,
                    "results": formatted_result,
                    "execution_status": "success",
                    "row_count": len(formatted_result) if isinstance(formatted_result, list) else 1
                }
                
            except Exception as exec_error:
                logger.error(f"Code execution error: {str(exec_error)}")
                return {
                    "error": f"Execution error: {str(exec_error)}",
                    "code": code,
                    "results": [],
                    "execution_status": "failed"
                }
                
        except Exception as e:
            logger.error(f"Error in code execution: {str(e)}")
            return {
                "error": str(e),
                "code": code,
                "results": [],
                "execution_status": "failed"
            }
    
    def _is_code_safe(self, code: str) -> bool:
        """
        Check if the code is safe to execute.
        
        Args:
            code (str): Code to check
            
        Returns:
            bool: True if safe
        """
        # Disallow dangerous operations
        dangerous_patterns = [
            'import', '__', 'exec', 'eval', 'open', 'file', 'input', 'raw_input',
            'compile', 'reload', 'globals', 'locals', 'vars', 'dir', 'help',
            'quit', 'exit', 'copyright', 'credits', 'license', 'os.', 'sys.',
            'subprocess', 'shutil', 'pickle', 'shelve', 'marshal', 'imp'
        ]
        
        code_lower = code.lower()
        for pattern in dangerous_patterns:
            if pattern in code_lower:
                logger.warning(f"Unsafe code pattern detected: {pattern}")
                return False
        
        # Only allow operations on 'df' and basic pandas functions
        try:
            # Parse the code to check AST
            parsed = ast.parse(code)
            return True
        except SyntaxError:
            return False
    
    def _format_result(self, result) -> List[Dict[str, Any]]:
        """
        Format execution result into consistent structure.
        
        Args:
            result: Raw result from code execution
            
        Returns:
            List[Dict]: Formatted results
        """
        if isinstance(result, dict):
            # Handle dictionary results (from .to_dict())
            if all(isinstance(v, (int, float)) for v in result.values()):
                # Simple key-value pairs
                return [{"key": k, "value": v} for k, v in result.items()]
            else:
                return [result]
        
        elif isinstance(result, list):
            # Already in list format
            return result
        
        elif isinstance(result, pd.Series):
            # Convert Series to dict
            return [{"key": k, "value": v} for k, v in result.to_dict().items()]
        
        elif isinstance(result, pd.DataFrame):
            # Convert DataFrame to records
            return result.to_dict('records')
        
        elif isinstance(result, (int, float, str)):
            # Single value
            return [{"value": result}]
        
        else:
            # Try to convert to string
            return [{"value": str(result)}]
    
    def process_analytics_query(self, question: str) -> Dict[str, Any]:
        """
        Complete analytics query processing pipeline.
        
        Args:
            question (str): User's analytical question
            
        Returns:
            Dict: Complete response with code, results, and metadata
        """
        logger.info(f"Processing analytics query: {question}")
        
        if not self.is_loaded:
            return {
                "error": "Analytics system not loaded",
                "question": question,
                "query_type": "analytics",
                "method": "Error"
            }
        
        # Step 1: Generate Pandas code
        generated_code = self.generate_pandas_code(question)
        logger.info(f"Generated code: {generated_code}")
        
        # Step 2: Execute code safely
        execution_result = self.execute_code_safely(generated_code)
        
        # Step 3: Add metadata
        execution_result.update({
            "question": question,
            "query_type": "analytics", 
            "processing_method": "Text-to-Code + Execution",
            "dataset_info": {
                "total_records": len(self.df),
                "columns": list(self.df.columns)
            }
        })
        
        return execution_result
    
    def get_dataset_info(self) -> Dict[str, Any]:
        """Get information about the loaded dataset."""
        if not self.is_loaded:
            return {"error": "Not loaded"}
        
        return {
            "total_records": len(self.df),
            "columns": list(self.df.columns),
            "data_types": self.df.dtypes.astype(str).to_dict(),
            "memory_usage": self.df.memory_usage(deep=True).sum(),
            "is_loaded": self.is_loaded
        }

# Initialize global instance
analytics_processor = AnalyticsProcessor()
