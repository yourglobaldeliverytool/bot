"""Base connector class for all data sources."""

import time
import logging
from typing import Optional, Dict, Any
import pandas as pd
from datetime import datetime

from bot.core.circuit_breaker import circuit_breaker, get_circuit_breaker_registry
from bot.core.rate_limiter import rate_limit, GlobalRateLimiter


class BaseDataConnector:
    """Base class for all data connectors.
    
    All connectors must inherit from this class and implement the required methods.
    Provides common functionality like request counting, error tracking, retry logic,
    circuit breaker protection, and rate limiting.
    """
    
    CONNECTOR_NAME = "base"
    
    # Retry configuration
    DEFAULT_MAX_RETRIES = 3
    DEFAULT_RETRY_DELAY = 1.0  # seconds
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the connector."""
        self.config = config or {}
        self.is_connected = False
        self.logger = logging.getLogger(__name__)
        
        # Request tracking
        self.request_count = 0
        self.error_count = 0
        self.last_request_time = None
        
        # Retry settings from config or defaults
        self.max_retries = self.config.get('max_retries', self.DEFAULT_MAX_RETRIES)
        self.retry_delay = self.config.get('retry_delay', self.DEFAULT_RETRY_DELAY)
        
        # Circuit breaker for this connector
        self.circuit_breaker = get_circuit_breaker_registry().get_or_create(
            self.CONNECTOR_NAME,
            max_failures=self.config.get('circuit_breaker_failures', 5),
            timeout=self.config.get('circuit_breaker_timeout', 300),
            reset_timeout=self.config.get('circuit_breaker_reset_timeout', 60)
        )
        
        # Rate limiter
        self.rate_limiter = GlobalRateLimiter.get()
        
        # Latency tracking
        self.latency_ms = []
        
    def connect(self) -> bool:
        """Connect to the data source.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            # Check circuit breaker state
            if self.circuit_breaker.get_state() == 'OPEN':
                self.logger.warning(
                    f"Circuit breaker is OPEN for {self.CONNECTOR_NAME}, "
                    f"skipping connection attempt"
                )
                return False
            
            self.is_connected = True
            return True
        except Exception as e:
            self.logger.error(f"Connection failed: {e}")
            self.is_connected = False
            self.error_count += 1
            return False
    
    def fetch_current_price(self, symbol: str) -> Optional[float]:
        """Fetch current price for a symbol.
        
        Args:
            symbol: Trading symbol (e.g., 'BTCUSDT')
            
        Returns:
            Current price or None if not available
        """
        raise NotImplementedError("Subclasses must implement fetch_current_price")
    
    def fetch_bars(
        self,
        symbol: str,
        timeframe: str,
        limit: Optional[int] = None
    ) -> pd.DataFrame:
        """Fetch historical bars for a symbol.
        
        Args:
            symbol: Trading symbol
            timeframe: Timeframe (e.g., '1h', '1d')
            limit: Number of bars to fetch
            
        Returns:
            DataFrame with OHLCV data
        """
        raise NotImplementedError("Subclasses must implement fetch_bars")
    
    def _fetch_with_retry(
        self,
        func: callable,
        *args,
        **kwargs
    ) -> Any:
        """Execute a function with retry logic and circuit breaker.
        
        Args:
            func: Function to call
            *args: Positional arguments
            **kwargs: Keyword arguments
            
        Returns:
            Function result or None if all retries fail
        """
        last_exception = None
        
        for attempt in range(self.max_retries):
            try:
                # Check circuit breaker
                if self.circuit_breaker.get_state() == 'OPEN':
                    self.logger.warning(
                        f"Circuit breaker OPEN for {self.CONNECTOR_NAME}, "
                        f"attempt {attempt + 1}/{self.max_retries}"
                    )
                    return None
                
                # Apply rate limiting
                endpoint_name = self.CONNECTOR_NAME
                if not self.rate_limiter.can_request(endpoint_name):
                    wait_time = self.rate_limiter.wait_until_available(endpoint_name)
                    self.logger.info(
                        f"Rate limited for {endpoint_name}, waiting {wait_time:.1f}s"
                    )
                    time.sleep(wait_time)
                
                # Execute function with circuit breaker protection
                start_time = time.time()
                result = self.circuit_breaker.call(func, *args, **kwargs)
                end_time = time.time()
                
                # Track latency
                latency = (end_time - start_time) * 1000  # ms
                self.latency_ms.append(latency)
                if len(self.latency_ms) > 100:
                    self.latency_ms.pop(0)
                
                # Consume rate limit token
                self.rate_limiter.consume(endpoint_name)
                
                self.request_count += 1
                self.last_request_time = datetime.utcnow()
                
                return result
                
            except Exception as e:
                last_exception = e
                self.error_count += 1
                self.logger.warning(
                    f"Error in {self.CONNECTOR_NAME} (attempt {attempt + 1}/{self.max_retries}): {e}"
                )
                
                # Exponential backoff
                if attempt < self.max_retries - 1:
                    delay = self.retry_delay * (2 ** attempt)
                    time.sleep(delay)
        
        self.logger.error(
            f"All retries failed for {self.CONNECTOR_NAME}: {last_exception}"
        )
        return None
    
    def get_status(self) -> Dict[str, Any]:
        """Get connector status.
        
        Returns:
            Dictionary with status information
        """
        avg_latency = (
            sum(self.latency_ms) / len(self.latency_ms)
            if self.latency_ms else 0
        )
        
        return {
            'connector': self.CONNECTOR_NAME,
            'is_connected': self.is_connected,
            'request_count': self.request_count,
            'error_count': self.error_count,
            'success_rate': (
                (self.request_count - self.error_count) / self.request_count * 100
                if self.request_count > 0 else 0
            ),
            'last_request_time': (
                self.last_request_time.isoformat()
                if self.last_request_time else None
            ),
            'circuit_breaker_state': self.circuit_breaker.get_state(),
            'avg_latency_ms': round(avg_latency, 2),
        }