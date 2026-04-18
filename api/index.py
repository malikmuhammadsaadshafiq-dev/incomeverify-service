from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from routes import auth, user, reports, helpers, stripe_connect

app = FastAPI(
    title="Income Verification Service API",
    description="Backend API for self-employed income verification service",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(user.router, prefix="/api/user", tags=["user"])
app.include_router(stripe_connect.router, prefix="/api", tags=["stripe"])
app.include_router(reports.router, prefix="/api/report", tags=["reports"])
app.include_router(helpers.router, prefix="/helpers", tags=["helpers"])

@app.get("/")
async def root():
    return {"message": "Income Verification Service API - Online"}

if __name__ == "__main__":
    uvicorn.run("api.index:app", host="0.0.0.0", port=8000, reload=True)