
from fastapi import APIRouter

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.get("/")
def get_documents():
    return {
        "message": "Documents API is working"
    }


@router.get("/{document_id}")
def get_document(document_id: int):
    return {
        "message": "Document details",
        "document_id": document_id
  }
  
