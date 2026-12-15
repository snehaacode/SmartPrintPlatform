
from fastapi import APIRouter

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.get("/")
def get_payments():
    return {
        "message": "Payments API is working"
    }


@router.get("/{payment_id}")
def get_payment(payment_id: int):
    return {
        "message": "Payment details",
        "payment_id": payment_id
    }
  
