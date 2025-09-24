from asyncio import Lock, gather, create_task, sleep

class TokenBucketRateLimiter:
    def __init__(self, bucket_size: int, refill_rate: int):
        self.tasks = []
        self.bucket_size = bucket_size
        self.refill_rate = refill_rate
        self.token = bucket_size
        self.lock = Lock()
        
    async def refill_bucket(self):
        while True:
            await self.lock.acquire()
            try:
                self.token = min(self.bucket_size, self.bucket + self.refill_rate)
            finally:
                self.lock.release()
            await sleep(1) # refill every second
            
    def start_refilling(self):
        self.tasks.append(create_task(self.refill_bucket(), name="refill_bucket_every_second"))
        
    async def validate_request(self):
        await self.lock.acquire()
        result = False
        try:
            if self.token > 0:
                self.token -= 1
                result = True
        finally:
            self.lock.release()
            print(f" {result} ***BUCKET: {self.bucket}")
            return result
    
    async def aclose(self):
        for task in self.tasks:
            if not task.done():
                task.cancel()
        if self.tasks:
            await gather(*self.tasks, return_exceptions=True)
        self.tasks.clear()
    
            
                