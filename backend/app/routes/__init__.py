# SmartPrint Platform API Routes
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.machines import router as machines_router
from app.routes.print_jobs import router as print_jobs_router
from app.routes.documents import router as documents_router
from app.routes.payments import router as payments_router


all_routers = [
    auth_router,
    users_router,
    machines_router,
    print_jobs_router,
    documents_router,
    payments_router
]
