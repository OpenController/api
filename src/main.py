from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from prometheus_client import make_asgi_app
import time
import redis
from .config import settings
from .database import engine, Base
from .api import mappings, controllers, users, reputation, health

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="OpenController API - Controller mapping repository with reputation system",
    docs_url="/docs",
    redoc_url="/redoc",
    # Use environment variable for servers
    servers=[
        {"url": settings.API_URL, "description": "Production"},
        {"url": "http://localhost:8000", "description": "Development"}
    ]
)

# CORS Middleware - uses env variable
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Trusted Host Middleware - uses env variable
if settings.BEHIND_PROXY:
    # Extract domain from DOMAIN setting
    allowed_hosts = [settings.DOMAIN, "localhost", "127.0.0.1"]
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=allowed_hosts
    )

# Redis connection
try:
    redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)
except Exception as e:
    print(f"Redis connection failed: {e}")
    redis_client = None

# Middleware for request logging and rate limiting
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    
    # Get real IP from Cloudflare headers
    if settings.TRUST_CLOUDFLARE:
        client_ip = request.headers.get("CF-Connecting-IP", request.client.host)
    else:
        client_ip = request.client.host
    
    # Rate limiting (if Redis is available)
    if redis_client and not request.url.path.startswith("/health"):
        rate_limit_key = f"rate_limit:{client_ip}:{int(time.time() / 60)}"
        current_requests = redis_client.incr(rate_limit_key)
        redis_client.expire(rate_limit_key, 60)
        
        if current_requests > settings.RATE_LIMIT_PER_MINUTE:
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded. Try again later."}
            )
    
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    response.headers["X-Real-IP"] = client_ip
    
    return response

# Include routers
app.include_router(health.router, tags=["Health"])
app.include_router(mappings.router, prefix=settings.API_V1_PREFIX, tags=["Mappings"])
app.include_router(controllers.router, prefix=settings.API_V1_PREFIX, tags=["Controllers"])
app.include_router(users.router, prefix=settings.API_V1_PREFIX, tags=["Users"])
app.include_router(reputation.router, prefix=settings.API_V1_PREFIX, tags=["Reputation"])

# Prometheus metrics endpoint
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "domain": settings.DOMAIN,  # Show configured domain
        "docs": f"{settings.API_URL}/docs",
        "health": f"{settings.API_URL}/health"
    }