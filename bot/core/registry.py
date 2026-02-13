"""
Registry system for dynamic loading and management of strategies and indicators.
Allows for pluggable, optional module loading at runtime.
"""

import logging
from typing import Dict, Type, Optional, List, Any
import importlib
import inspect
from bot.core.interfaces import Strategy, Indicator, Notifier


class BaseRegistry:
    """
    Base registry class for managing plugin-like components.
    Provides methods for registering, retrieving, and listing components.
    """
    
    def __init__(self, registry_name: str):
        """
        Initialize the registry.
        
        Args:
            registry_name: Name of the registry (for logging purposes)
        """
        self.registry_name = registry_name
        self._registry: Dict[str, Type] = {}
        self.logger = logging.getLogger(__name__)
    
    def register(self, name: str, component_class: Type) -> None:
        """
        Register a component class.
        
        Args:
            name: Unique identifier for the component
            component_class: Class to register (must be a subclass of the base type)
            
        Raises:
            ValueError: If component_class is not a valid subclass
        """
        self._registry[name] = component_class
    
    def get(self, name: str) -> Optional[Type]:
        """
        Retrieve a registered component class by name.
        
        Args:
            name: Name of the component to retrieve
            
        Returns:
            Component class if found, None otherwise
        """
        return self._registry.get(name)
    
    def exists(self, name: str) -> bool:
        """
        Check if a component is registered.
        
        Args:
            name: Name to check
            
        Returns:
            True if registered, False otherwise
        """
        return name in self._registry
    
    def list_all(self) -> List[str]:
        """
        List all registered component names.
        
        Returns:
            List of registered names
        """
        return list(self._registry.keys())
    
    def get_all(self) -> Dict[str, Type]:
        """
        Get all registered components.
        
        Returns:
            Dictionary of all registered components
        """
        return self._registry.copy()
    
    def unregister(self, name: str) -> bool:
        """
        Unregister a component.
        
        Args:
            name: Name of the component to unregister
            
        Returns:
            True if component was unregistered, False if not found
        """
        if name in self._registry:
            del self._registry[name]
            return True
        return False
    
    def clear(self) -> None:
        """Clear all registered components."""
        self._registry.clear()


class StrategyRegistry(BaseRegistry):
    """
    Registry for managing trading strategies.
    Allows dynamic loading and retrieval of strategy classes.
    """
    
    def __init__(self):
        """Initialize the strategy registry."""
        super().__init__("StrategyRegistry")
        self.logger = logging.getLogger(f"{__name__}.StrategyRegistry")
    
    def register(self, name: str, strategy_class: Type[Strategy]) -> None:
        """
        Register a strategy class.
        
        Args:
            name: Unique identifier for the strategy
            strategy_class: Strategy class to register
            
        Raises:
            TypeError: If strategy_class is not a subclass of Strategy
        """
        if not inspect.isclass(strategy_class) or not issubclass(strategy_class, Strategy):
            raise TypeError(f"{strategy_class} must be a subclass of Strategy")
        super().register(name, strategy_class)
    
    def create_instance(self, name: str, parameters: Optional[Dict[str, Any]] = None) -> Optional[Strategy]:
        """
        Create an instance of a registered strategy.
        
        Args:
            name: Name of the strategy to instantiate
            parameters: Optional parameters to pass to the strategy constructor
            
        Returns:
            Strategy instance if found and successfully created, None otherwise
        """
        strategy_class = self.get(name)
        if strategy_class is None:
            self.logger.warning(f"Strategy not found in registry: {name}")
            return None
        return strategy_class(name, parameters or {})
    
    def load_from_module(self, module_path: str) -> int:
        """
        Dynamically load and register all strategies from a module.
        
        Args:
            module_path: Python module path (e.g., 'bot.strategies.trend_following')
            
        Returns:
            Number of strategies loaded
            
        Raises:
            ImportError: If module cannot be imported
        """
        module = importlib.import_module(module_path)
        count = 0
        
        for name, obj in inspect.getmembers(module, inspect.isclass):
            if (obj is not Strategy and 
                issubclass(obj, Strategy) and 
                obj.__module__ == module_path):
                strategy_name = getattr(obj, 'STRATEGY_NAME', obj.__name__)
                self.register(strategy_name, obj)
                count += 1
        
        return count


class IndicatorRegistry(BaseRegistry):
    """
    Registry for managing technical indicators.
    Allows dynamic loading and retrieval of indicator classes.
    """
    
    def __init__(self):
        """Initialize the indicator registry."""
        super().__init__("IndicatorRegistry")
        self.logger = logging.getLogger(f"{__name__}.IndicatorRegistry")
    
    def register(self, name: str, indicator_class: Type[Indicator]) -> None:
        """
        Register an indicator class.
        
        Args:
            name: Unique identifier for the indicator
            indicator_class: Indicator class to register
            
        Raises:
            TypeError: If indicator_class is not a subclass of Indicator
        """
        if not inspect.isclass(indicator_class) or not issubclass(indicator_class, Indicator):
            raise TypeError(f"{indicator_class} must be a subclass of Indicator")
        super().register(name, indicator_class)
    
    def create_instance(self, name: str, parameters: Optional[Dict[str, Any]] = None) -> Optional[Indicator]:
        """
        Create an instance of a registered indicator.
        
        Args:
            name: Name of the indicator to instantiate
            parameters: Optional parameters to pass to the indicator constructor
            
        Returns:
            Indicator instance if found and successfully created, None otherwise
        """
        indicator_class = self.get(name)
        if indicator_class is None:
            return None
        return indicator_class(name, parameters or {})
    
    def load_from_module(self, module_path: str) -> int:
        """
        Dynamically load and register all indicators from a module.
        
        Args:
            module_path: Python module path (e.g., 'bot.indicators.sma')
            
        Returns:
            Number of indicators loaded
            
        Raises:
            ImportError: If module cannot be imported
        """
        module = importlib.import_module(module_path)
        count = 0
        
        for name, obj in inspect.getmembers(module, inspect.isclass):
            if (obj is not Indicator and 
                issubclass(obj, Indicator) and 
                obj.__module__ == module_path):
                indicator_name = getattr(obj, 'INDICATOR_NAME', obj.__name__)
                self.register(indicator_name, obj)
                count += 1
        
        return count


class NotifierRegistry(BaseRegistry):
    """
    Registry for managing notification systems.
    Allows dynamic loading and retrieval of notifier classes.
    """
    
    def __init__(self):
        """Initialize the notifier registry."""
        super().__init__("NotifierRegistry")
        self.logger = logging.getLogger(f"{__name__}.NotifierRegistry")
    
    def register(self, name: str, notifier_class: Type[Notifier]) -> None:
        """
        Register a notifier class.
        
        Args:
            name: Unique identifier for the notifier
            notifier_class: Notifier class to register
            
        Raises:
            TypeError: If notifier_class is not a subclass of Notifier
        """
        if not inspect.isclass(notifier_class) or not issubclass(notifier_class, Notifier):
            raise TypeError(f"{notifier_class} must be a subclass of Notifier")
        super().register(name, notifier_class)
    
    def create_instance(self, name: str, parameters: Optional[Dict[str, Any]] = None) -> Optional[Notifier]:
        """
        Create an instance of a registered notifier.
        
        Args:
            name: Name of the notifier to instantiate
            parameters: Optional parameters to pass to the notifier constructor
            
        Returns:
            Notifier instance if found and successfully created, None otherwise
        """
        notifier_class = self.get(name)
        if notifier_class is None:
            return None
        return notifier_class(name, parameters or {})
    
    def load_from_module(self, module_path: str) -> int:
        """
        Dynamically load and register all notifiers from a module.
        
        Args:
            module_path: Python module path (e.g., 'bot.notifiers.telegram_notifier')
            
        Returns:
            Number of notifiers loaded
            
        Raises:
            ImportError: If module cannot be imported
        """
        module = importlib.import_module(module_path)
        count = 0
        
        for name, obj in inspect.getmembers(module, inspect.isclass):
            if (obj is not Notifier and 
                issubclass(obj, Notifier) and 
                obj.__module__ == module_path):
                notifier_name = getattr(obj, 'NOTIFIER_NAME', obj.__name__)
                self.register(notifier_name, obj)
                count += 1
        
        return count