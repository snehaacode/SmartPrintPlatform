
from fastapi import APIRouter

router = APIRouter(
    prefix="/machines",
    tags=["Machines"]
)


@router.get("/")
def get_machines():
    return {
        "message": "Machines API is working"
    }


@router.get("/{machine_id}")
def get_machine(machine_id: int):
    return {
        "message": "Machine details",
        "machine_id": machine_id
}
  
