from fastapi import FastAPI, status
import logging
import dotenv
from fastapi.routing import JSONResponse
from rate_limiter import TokenBucketRateLimiter
from healthcheck import router as health_router
from limited_endpoint import router as limited_router
import uvicorn

APP_PORT = 8001

RATE_LIMIT_EXCLUDED_PATHS = {
    "/healthcheck",
    "/healthz",
    "/docs",
    "/openapi.json",
    "/redoc"
}

limiter = TokenBucketRateLimiter(bucket_size=3, refill_rate=1)

async def lifecycle(app: FastAPI):
    limiter.start_refilling()
    try:
        yield
    finally:
        await limiter.aclose()
        
app = FastAPI(lifespan=lifecycle)

@app.middleware("http")
async def rate_limit_filter(request, call_next):
    if request.url.path in RATE_LIMIT_EXCLUDED_PATHS:
        return await call_next(request)
    if not await limiter.validate_request():
        return JSONResponse(content={"detail": "Too many requests"}, status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                            headers={"x-try-again-after":"1"})
    return await call_next(request)

app.include_router(health_router)
app.include_router(limited_router)

if __name__=="__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=APP_PORT, reload=True)
    