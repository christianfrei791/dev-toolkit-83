class AutoClickerError(Exception):
    """Base exception for dev-toolkit-83."""
    pass

class ConfigurationError(AutoClickerError):
    """Raised when input parameters are invalid."""
    pass

class InputDeviceError(AutoClickerError):
    """Raised when mouse or keyboard control fails."""
    pass

class ExecutionTimeoutError(AutoClickerError):
    """Raised when click sequence exceeds duration limits."""
    pass

def validate_click_interval(interval: float):
    """Ensures click interval is within safe bounds."""
    if interval < 0.01:
        raise ConfigurationError(f"Interval {interval}s too low, min 0.01s")

def handle_device_interaction(func):
    """Decorator for wrapping hardware interactions."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            raise InputDeviceError(f"Hardware interface failed: {e}") from e
    return wrapper