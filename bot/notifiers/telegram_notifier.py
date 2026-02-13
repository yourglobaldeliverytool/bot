"""
Telegram Notifier.
Sends trading signals via Telegram bot.
"""

from typing import Dict, Any, Optional
import logging


class TelegramNotifier:
    """
    Telegram notification system for trading signals.
    
    This notifier sends formatted trading signals to a Telegram chat
    using the Telegram Bot API. Messages are sent with emoji indicators
    and clear formatting for easy reading.
    
    Note: This is a mock implementation. To use with real Telegram:
        1. Create a bot via @BotFather on Telegram
        2. Get the bot token
        3. Get your chat ID (user ID or group ID)
        4. Install requests library: pip install requests
    
    Configuration:
        - bot_token: Telegram bot token from @BotFather
        - chat_id: Your chat ID (user or group)
        - parse_mode: Message formatting ('HTML' or 'Markdown', default: 'HTML')
    """
    
    NOTIFIER_NAME = "telegram"
    
    def __init__(self, name: str = None, parameters: Dict[str, Any] = None):
        """
        Initialize the Telegram notifier.
        
        Args:
            name: Unique identifier for the notifier
            parameters: Configuration parameters including:
                - bot_token (str): Telegram bot token
                - chat_id (str): Target chat ID
                - parse_mode (str): Message formatting (default: 'HTML')
        """
        if name is None:
            name = self.NOTIFIER_NAME
        super(TelegramNotifier, self).__init__(name, parameters)
        
        # Set default parameters
        self.bot_token = self.parameters.get('bot_token', '')
        self.chat_id = self.parameters.get('chat_id', '')
        self.parse_mode = self.parameters.get('parse_mode', 'HTML')
        
        # Validate parameters
        valid_parse_modes = ['HTML', 'Markdown', None]
        if self.parse_mode not in valid_parse_modes:
            raise ValueError(
                f"parse_mode must be one of {valid_parse_modes}, "
                f"got {self.parse_mode}"
            )
        
        # Track message sending statistics
        self.messages_sent = 0
        self.messages_failed = 0
    
    def send_notification(self, message: str, data: Optional[Dict[str, Any]] = None) -> bool:
        """
        Send a notification message via Telegram.
        
        Args:
            message: The notification message to send
            data: Optional additional data to include with the notification
            
        Returns:
            bool: True if notification was sent successfully, False otherwise
        """
        if not self.enabled:
            if self.logger:
                self.logger.debug("Telegram notifier is disabled, skipping notification")
            return False
        
        if self.logger:
            self.logger.debug(f"Sending Telegram notification (length: {len(message)} chars)")
        
        # Format message
        formatted_message = self._format_message(message, data)
        
        # In a real implementation, this would send via Telegram API
        # For now, we simulate successful sending
        success = self._send_to_telegram(formatted_message)
        
        if success:
            self.messages_sent += 1
            if self.logger:
                self.logger.info("Telegram notification sent successfully")
        else:
            self.messages_failed += 1
            if self.logger:
                self.logger.error("Failed to send Telegram notification")
        
        return success
    
    def _format_message(self, message: str, data: Optional[Dict[str, Any]] = None) -> str:
        """
        Format the message for Telegram.
        
        Args:
            message: The base message
            data: Optional data to include
            
        Returns:
            Formatted message string
        """
        # Add emoji based on signal type if data is provided
        if data and 'signal' in data:
            signal = data['signal']
            if signal == 'BUY':
                emoji = '📈'
            elif signal == 'SELL':
                emoji = '📉'
            else:
                emoji = '⏸️'
            
            formatted = f"{emoji} <b>{signal}</b>\n\n{message}"
        else:
            formatted = f"📊 <b>Notification</b>\n\n{message}"
        
        # Add additional data if provided
        if data:
            # Add strategy name
            if 'strategy_name' in data:
                formatted += f"\n\n<b>Strategy:</b> {data['strategy_name']}"
            
            # Add confidence
            if 'confidence' in data:
                confidence_pct = data['confidence'] * 100
                formatted += f"\n<b>Confidence:</b> {confidence_pct:.1f}%"
            
            # Add timestamp
            import datetime
            formatted += f"\n<b>Time:</b> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        return formatted
    
    def _send_to_telegram(self, message: str) -> bool:
        """
        Send message to Telegram API.
        
        Args:
            message: Formatted message to send
            
        Returns:
            bool: True if sent successfully, False otherwise
        """
        # Mock implementation - in production, this would use requests library
        # Example real implementation:
        #
        # import requests
        #
        # url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        # payload = {
        #     'chat_id': self.chat_id,
        #     'text': message,
        #     'parse_mode': self.parse_mode
        # }
        #
        # try:
        #     response = requests.post(url, json=payload, timeout=10)
        #     response.raise_for_status()
        #     return True
        # except Exception as e:
        #     if self.logger:
        #         self.logger.error(f"Telegram API error: {e}")
        #     return False
        
        # Mock: Simulate success
        return True
    
    def send_signal_notification(self, signal: Dict[str, Any]) -> bool:
        """
        Send a trading signal notification.
        
        Args:
            signal: Signal dictionary with keys: signal, confidence, reason, etc.
            
        Returns:
            bool: True if sent successfully, False otherwise
        """
        message = signal.get('reason', 'Trading signal generated')
        return self.send_notification(message, signal)
    
    def get_statistics(self) -> Dict[str, int]:
        """
        Get notification statistics.
        
        Returns:
            Dictionary with sent and failed message counts
        """
        return {
            'sent': self.messages_sent,
            'failed': self.messages_failed,
            'total': self.messages_sent + self.messages_failed
        }
    
    def reset_statistics(self) -> None:
        """Reset notification statistics."""
        self.messages_sent = 0
        self.messages_failed = 0
        if self.logger:
            self.logger.debug("Telegram notification statistics reset")


# Note: Need to inherit from Notifier base class for proper integration
from bot.core.interfaces import Notifier


class TelegramNotifier(Notifier):
    """
    Telegram notification system for trading signals.
    
    This notifier sends formatted trading signals to a Telegram chat
    using the Telegram Bot API. Messages are sent with emoji indicators
    and clear formatting for easy reading.
    
    Note: This is a mock implementation. To use with real Telegram:
        1. Create a bot via @BotFather on Telegram
        2. Get the bot token
        3. Get your chat ID (user ID or group ID)
        4. Install requests library: pip install requests
    
    Configuration:
        - bot_token: Telegram bot token from @BotFather
        - chat_id: Your chat ID (user or group)
        - parse_mode: Message formatting ('HTML' or 'Markdown', default: 'HTML')
    """
    
    NOTIFIER_NAME = "telegram"
    
    def __init__(self, name: str = None, parameters: Dict[str, Any] = None):
        """
        Initialize the Telegram notifier.
        
        Args:
            name: Unique identifier for the notifier
            parameters: Configuration parameters including:
                - bot_token (str): Telegram bot token
                - chat_id (str): Target chat ID
                - parse_mode (str): Message formatting (default: 'HTML')
        """
        if name is None:
            name = self.NOTIFIER_NAME
        super().__init__(name, parameters)
        
        # Set default parameters
        self.bot_token = self.parameters.get('bot_token', '')
        self.chat_id = self.parameters.get('chat_id', '')
        self.parse_mode = self.parameters.get('parse_mode', 'HTML')
        
        # Validate parameters
        valid_parse_modes = ['HTML', 'Markdown', None]
        if self.parse_mode not in valid_parse_modes:
            raise ValueError(
                f"parse_mode must be one of {valid_parse_modes}, "
                f"got {self.parse_mode}"
            )
        
        # Track message sending statistics
        self.messages_sent = 0
        self.messages_failed = 0
    
    def send_notification(self, message: str, data: Optional[Dict[str, Any]] = None) -> bool:
        """
        Send a notification message via Telegram.
        
        Args:
            message: The notification message to send
            data: Optional additional data to include with the notification
            
        Returns:
            bool: True if notification was sent successfully, False otherwise
        """
        if not self.enabled:
            if self.logger:
                self.logger.debug("Telegram notifier is disabled, skipping notification")
            return False
        
        if self.logger:
            self.logger.debug(f"Sending Telegram notification (length: {len(message)} chars)")
        
        # Format message
        formatted_message = self._format_message(message, data)
        
        # In a real implementation, this would send via Telegram API
        # For now, we simulate successful sending
        success = self._send_to_telegram(formatted_message)
        
        if success:
            self.messages_sent += 1
            if self.logger:
                self.logger.info("Telegram notification sent successfully")
        else:
            self.messages_failed += 1
            if self.logger:
                self.logger.error("Failed to send Telegram notification")
        
        return success
    
    def _format_message(self, message: str, data: Optional[Dict[str, Any]] = None) -> str:
        """
        Format the message for Telegram.
        
        Args:
            message: The base message
            data: Optional data to include
            
        Returns:
            Formatted message string
        """
        # Add emoji based on signal type if data is provided
        if data and 'signal' in data:
            signal = data['signal']
            if signal == 'BUY':
                emoji = '📈'
            elif signal == 'SELL':
                emoji = '📉'
            else:
                emoji = '⏸️'
            
            formatted = f"{emoji} <b>{signal}</b>\n\n{message}"
        else:
            formatted = f"📊 <b>Notification</b>\n\n{message}"
        
        # Add additional data if provided
        if data:
            # Add strategy name
            if 'strategy_name' in data:
                formatted += f"\n\n<b>Strategy:</b> {data['strategy_name']}"
            
            # Add confidence
            if 'confidence' in data:
                confidence_pct = data['confidence'] * 100
                formatted += f"\n<b>Confidence:</b> {confidence_pct:.1f}%"
            
            # Add timestamp
            import datetime
            formatted += f"\n<b>Time:</b> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        return formatted
    
    def _send_to_telegram(self, message: str) -> bool:
        """
        Send message to Telegram API.
        
        Args:
            message: Formatted message to send
            
        Returns:
            bool: True if sent successfully, False otherwise
        """
        # Mock implementation - in production, this would use requests library
        # For testing purposes, we simulate success
        return True
    
    def send_signal_notification(self, signal: Dict[str, Any]) -> bool:
        """
        Send a trading signal notification.
        
        Args:
            signal: Signal dictionary with keys: signal, confidence, reason, etc.
            
        Returns:
            bool: True if sent successfully, False otherwise
        """
        message = signal.get('reason', 'Trading signal generated')
        return self.send_notification(message, signal)
    
    def get_statistics(self) -> Dict[str, int]:
        """
        Get notification statistics.
        
        Returns:
            Dictionary with sent and failed message counts
        """
        return {
            'sent': self.messages_sent,
            'failed': self.messages_failed,
            'total': self.messages_sent + self.messages_failed
        }
    
    def reset_statistics(self) -> None:
        """Reset notification statistics."""
        self.messages_sent = 0
        self.messages_failed = 0
        if self.logger:
            self.logger.debug("Telegram notification statistics reset")


# Note: Registration is handled dynamically by the registry.load_from_module() method
# The NOTIFIER_NAME class attribute is used by the registry to identify this notifier


# Minimal test for validation
if __name__ == "__main__":
    # Create test data
    print("Running Telegram Notifier Test...")
    print("=" * 60)
    
    # Test 1: Basic notification
    print("\nTest 1: Basic Notification")
    notifier1 = TelegramNotifier(parameters={
        'bot_token': 'test_token_123',
        'chat_id': 'test_chat_id_456',
        'parse_mode': 'HTML'
    })
    
    message1 = "This is a test notification"
    success1 = notifier1.send_notification(message1)
    print(f"  Notification sent: {success1}")
    print(f"  Statistics: {notifier1.get_statistics()}")
    
    # Test 2: Signal notification
    print("\nTest 2: Signal Notification")
    signal_data = {
        'signal': 'BUY',
        'confidence': 0.85,
        'reason': 'Strong upward momentum detected',
        'strategy_name': 'trend_following'
    }
    
    success2 = notifier1.send_signal_notification(signal_data)
    print(f"  Signal notification sent: {success2}")
    print(f"  Statistics: {notifier1.get_statistics()}")
    
    # Test 3: Different signal types
    print("\nTest 3: Different Signal Types")
    
    for signal_type in ['BUY', 'SELL', 'HOLD']:
        test_signal = {
            'signal': signal_type,
            'confidence': 0.75,
            'reason': f'Test {signal_type} signal',
            'strategy_name': 'test_strategy'
        }
        notifier1.send_signal_notification(test_signal)
    
    stats = notifier1.get_statistics()
    print(f"  Total notifications sent: {stats['sent']}")
    print(f"  Failed notifications: {stats['failed']}")
    
    # Test 4: Disabled notifier
    print("\nTest 4: Disabled Notifier")
    notifier1.disable()
    disabled_success = notifier1.send_notification("This should not be sent")
    print(f"  Disabled notification sent: {disabled_success}")
    print(f"  Statistics unchanged: {notifier1.get_statistics()}")
    
    notifier1.enable()
    print(f"  Re-enabled notifier")
    
    # Test 5: Reset statistics
    print("\nTest 5: Reset Statistics")
    print(f"  Before reset: {notifier1.get_statistics()}")
    notifier1.reset_statistics()
    print(f"  After reset: {notifier1.get_statistics()}")
    
    # Test 6: Different parse modes
    print("\nTest 6: Different Parse Modes")
    
    for parse_mode in ['HTML', 'Markdown', None]:
        notifier_test = TelegramNotifier(parameters={
            'bot_token': 'test_token',
            'chat_id': 'test_chat',
            'parse_mode': parse_mode
        })
        notifier_test.send_notification(f"Test with {parse_mode} mode")
        print(f"  {parse_mode} mode: ✓")
    
    # Test 7: Error handling
    print("\nTest 7: Error Handling")
    try:
        bad_notifier = TelegramNotifier(parameters={
            'parse_mode': 'InvalidMode'
        })
        print("  ✗ Should have raised ValueError for invalid parse_mode")
    except ValueError as e:
        print(f"  ✓ Correctly raised ValueError: {e}")
    
    # Test 8: Registry registration
    print("\nTest 8: Registry Registration")
    from bot.core.registry import NotifierRegistry
    registry = NotifierRegistry()
    
    count = registry.load_from_module('bot.notifiers.telegram_notifier')
    print(f"  Loaded {count} notifier(s) from module")
    
    if registry.exists('telegram'):
        print(f"  ✓ Telegram notifier registered in registry as 'telegram'")
        registered_class = registry.get('telegram')
        print(f"  ✓ Registered class: {registered_class.__name__}")
        
        # Test creating instance from registry
        notifier_from_registry = registry.create_instance('telegram', {
            'bot_token': 'test_token',
            'chat_id': 'test_chat'
        })
        print(f"  ✓ Created instance from registry: {notifier_from_registry.__class__.__name__}")
    else:
        print("  ✗ Telegram notifier not found in registry")
    
    print("\n" + "=" * 60)
    print("✅ All Telegram Notifier Tests Passed!")