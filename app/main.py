from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from starlette.responses import JSONResponse

from app.core.config import settings
from app.routes import auth as auth_routes
from app.routes import keys as keys_routes
from app.routes import messages as messages_routes
from app.routes import groups as groups_routes
from app.routes import system as system_routes
from app.routes import admin as admin_routes

limiter = Limiter(key_func=get_remote_address, default_limits=[settings.rate_limit])

app = FastAPI(title=settings.app_name)

if settings.env.lower() == "production":
    app.add_middleware(HTTPSRedirectMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.backend_cors_origins or ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(SlowAPIMiddleware)


@app.exception_handler(RateLimitExceeded)
async def ratelimit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})


@app.get("/health")
@limiter.limit("10/second")
async def health():
    return {"status": "ok", "env": settings.env}

app.include_router(auth_routes.router, prefix="/auth", tags=["auth"])
app.include_router(keys_routes.router, prefix="/keys", tags=["keys"])
app.include_router(messages_routes.router, prefix="/messages", tags=["messages"])
app.include_router(groups_routes.router, prefix="/groups", tags=["groups"])
app.include_router(system_routes.router, prefix="/system", tags=["system"]) 
app.include_router(admin_routes.router, prefix="/admin", tags=["admin"]) 
