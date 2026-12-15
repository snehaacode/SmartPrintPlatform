
from fastapi import FastAPI
from app.routes import all_routers
app = FastAPI(
    title="SmartPrint Platform API",
    description="Multi-Machine Smart Printing Management System",
    version="1.0.0"
)
for router in all_routers:
    app.include_router(router)
@app.get("/")
def home():
    return {
        "message": "Welcome to SmartPrint Platform",
        "platform": "SmartPrint",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "SmartPrint Backend"
}
  
