from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

class BaseConnector(ABC):
    """Base class for all integration connectors"""
    
    def __init__(self, credentials: Dict[str, Any], config: Optional[Dict] = None):
        self.credentials = credentials
        self.config = config or {}
    
    @abstractmethod
    async def authenticate(self) -> Dict[str, Any]:
        """Perform authentication (e.g., OAuth)"""
        pass
    
    @abstractmethod
    async def fetch_data(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Fetch data from the integration"""
        pass
    
    @abstractmethod
    async def sync_data(self) -> Dict[str, Any]:
        """Perform full data synchronization"""
        pass
    
    @abstractmethod
    async def disconnect(self) -> None:
        """Clean up and disconnect"""
        pass
