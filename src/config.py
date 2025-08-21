#!/usr/bin/env python3
"""
Environment Configuration Manager
Handles loading and validating API keys and configuration
"""

import os
from dotenv import load_dotenv
from typing import Optional, Dict, Any

class EnvironmentConfig:
    """Manages environment variables and API keys"""
    
    def __init__(self):
        """Initialize environment configuration"""
        # Load environment variables from .env file
        load_dotenv()
        
        # API Keys
        self.gemini_api_key = os.getenv('GEMINI_API_KEY')
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')
        self.ngrok_authtoken = os.getenv('NGROK_AUTHTOKEN')
        
        # Application settings
        self.app_env = os.getenv('APP_ENV', 'development')
        self.debug = os.getenv('DEBUG', 'false').lower() == 'true'
        self.log_level = os.getenv('LOG_LEVEL', 'INFO')
        
    def get_api_keys(self) -> Dict[str, Optional[str]]:
        """Get all available API keys"""
        return {
            'gemini': self.gemini_api_key,
            'openai': self.openai_api_key,
            'anthropic': self.anthropic_api_key,
            'ngrok': self.ngrok_authtoken
        }
    
    def validate_api_keys(self) -> Dict[str, Any]:
        """Validate and report API key status"""
        keys = self.get_api_keys()
        validation = {}
        
        for service, key in keys.items():
            if key and key != f'your_{service}_api_key_here':
                validation[service] = {
                    'status': 'configured',
                    'available': True,
                    'key_preview': f"{key[:8]}...{key[-4:]}" if len(key) > 12 else "***"
                }
            else:
                validation[service] = {
                    'status': 'not_configured',
                    'available': False,
                    'key_preview': 'None'
                }
        
        return validation
    
    def get_primary_llm_key(self) -> Optional[str]:
        """Get the primary LLM API key (prioritize Gemini)"""
        if self.gemini_api_key and self.gemini_api_key != 'your_gemini_api_key_here':
            return self.gemini_api_key
        elif self.openai_api_key and self.openai_api_key != 'your_openai_api_key_here':
            return self.openai_api_key
        elif self.anthropic_api_key and self.anthropic_api_key != 'your_anthropic_api_key_here':
            return self.anthropic_api_key
        return None
    
    def get_config_status(self) -> Dict[str, Any]:
        """Get comprehensive configuration status"""
        api_validation = self.validate_api_keys()
        primary_key = self.get_primary_llm_key()
        
        return {
            'environment': self.app_env,
            'debug_mode': self.debug,
            'log_level': self.log_level,
            'api_keys': api_validation,
            'primary_llm': 'configured' if primary_key else 'not_configured',
            'llm_capabilities': primary_key is not None,
            'fallback_mode': primary_key is None
        }

# Global configuration instance
config = EnvironmentConfig()
