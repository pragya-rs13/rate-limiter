from time import monotonic
from asyncio import Lock

class FixedWindowLimiter:
    def __init__(self, bucket_size=3, refill_rate=1) -> None:
        self.bucket_size = bucket_size
        self.refill_rate = refill_rate
        self.tokens = float(bucket_size)
        self.last = monotonic()
        self.lock = Lock()
        
    async def validate_request(self):
        async with self.lock:
            now = monotonic()
            elapsed = now - self.last
            self.last = now
            
            self.tokens = min(
                self.bucket_size, self.tokens + elapsed * self.refill_rate
            )
            if self.tokens >= 1.0:
                self.tokens -= 1.0
                return True
            
            return False
        
    def __del__(self):
        with self.lock:
            print("Destroying Fixed Window Counter Limiter")
