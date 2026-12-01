import time
import threading
from typing import Callable

class ClickOptimizer:
    """Utility for efficient mouse event scheduling."""
    def __init__(self, interval: float):
        self.interval = interval
        self._running = False

    def precision_sleep(self, duration: float) -> None:
        """High-precision sleep using busy-wait for sub-millisecond accuracy."""
        end_time = time.perf_counter() + duration
        while time.perf_counter() < end_time:
            if duration > 0.001:
                time.sleep(0.0005)

    def run_click_loop(self, action: Callable[[], None], stop_event: threading.Event):
        """Optimized execution loop minimizing context switching overhead."""
        last_click = time.perf_counter()
        while not stop_event.is_set():
            current_time = time.perf_counter()
            if current_time - last_click >= self.interval:
                action()
                last_click = current_time
            else:
                self.precision_sleep(self.interval / 10)

def get_optimized_intervals(target_cps: float) -> float:
    """Converts clicks per second to steady-state interval."""
    if target_cps <= 0:
        return 1.0
    return max(0.001, 1.0 / target_cps)