"""
Enhanced XAgent Integration for L3AGI Framework
Replaces subprocess-based integration with direct XAgent API integration
"""

import os
import sys
from pathlib import Path
from typing import Dict, Any, Optional, List
import logging
from dataclasses import dataclass

# Add XAgent to Python path
XAGENT_ROOT = Path(__file__).parent.parent.parent / "external" / "XAgent"
sys.path.insert(0, str(XAGENT_ROOT))

from XAgent.core import XAgentCoreComponents
from XAgent.config import CONFIG as XAGENT_CONFIG
from XAgent.workflow.task_handler import TaskHandler
from XAgent.workflow.plan_exec import PlanAgent
from XAgent.utils import RequiredAbilities
from XAgent.data_structure.tree import TaskNode
from XAgent.message_history import Message

@dataclass
class L3AGIConfig:
    """Configuration for L3AGI-specific settings"""
    api_key: str = None
    model: str = "gpt-4-32k"
    temperature: float = 0.2
    max_tokens: int = 4000
    timeout: int = 300
    enable_summary: bool = True
    enable_ask_human: bool = False

class L3AGIAgent:
    """Enhanced XAgent integration for L3AGI framework"""
    
    def __init__(self, config: L3AGIConfig = None):
        self.config = config or L3AGIConfig()
        self.logger = logging.getLogger("L3AGI.XAgent")
        self.core = None
        self.task_handler = None
        
    def initialize(self) -> bool:
        """Initialize XAgent core components"""
        try:
            # Configure XAgent with L3AGI settings
            XAGENT_CONFIG.default_completion_kwargs.update({
                'model': self.config.model,
                'temperature': self.config.temperature,
                'request_timeout': self.config.timeout
            })
            
            if self.config.api_key:
                XAGENT_CONFIG.api_keys[self.config.model] = [{
                    'api_key': self.config.api_key,
                    'model': self.config.model
                }]
            
            # Initialize core components
            self.core = XAgentCoreComponents()
            self.logger.info("L3AGI XAgent initialized successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize L3AGI XAgent: {e}")
            return False
    
    def create_task(self, task_description: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Create and execute a task using XAgent"""
        if not self.core:
            if not self.initialize():
                return {"success": False, "error": "Failed to initialize XAgent"}
        
        try:
            # Build task parameters
            task_param = {
                "query": task_description,
                "config": XAGENT_CONFIG,
                "context": context or {}
            }
            
            # Create task handler
            self.task_handler = TaskHandler(
                xagent_core=self.core,
                xagent_param=task_param
            )
            
            # Execute task
            result = self.task_handler.execute()
            
            return {
                "success": True,
                "result": result,
                "task_id": self.task_handler.task_id
            }
            
        except Exception as e:
            self.logger.error(f"Task execution failed: {e}")
            return {"success": False, "error": str(e)}
    
    def execute_conversation(self, messages: List[Dict[str, str]], tools: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Execute a conversation with tools"""
        try:
            # Build conversation context
            conversation_text = "\n".join([f"{msg['role']}: {msg['content']}" for msg in messages])
            
            # Create task with conversation context
            context = {
                "conversation": messages,
                "tools": tools or [],
                "mode": "conversation"
            }
            
            return self.create_task(conversation_text, context)
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def get_conversation_history(self) -> List[Dict[str, Any]]:
        """Retrieve conversation history"""
        if not self.task_handler:
            return []
        
        try:
            # Get interaction history from recorder
            history = self.core.recorder.get_history()
            return [{"role": msg.role, "content": msg.content} for msg in history]
        except:
            return []
    
    def cleanup(self):
        """Clean up resources"""
        if self.core:
            try:
                self.core.close()
            except:
                pass

# Global instance
l3agi_agent = L3AGIAgent()

def run_l3agi_task(task_text: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
    """Main entry point for L3AGI task execution"""
    return l3agi_agent.create_task(task_text, context)

def run_l3agi_conversation(messages: List[Dict[str, str]], tools: List[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Main entry point for L3AGI conversation"""
    return l3agi_agent.execute_conversation(messages, tools)
