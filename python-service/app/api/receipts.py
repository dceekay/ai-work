from fastapi import APIRouter, HTTPException
from app.models.receipt import Receipt
from app.services.points import calculate_points
from app.services.storage import storage
import uuid

router = APIRouter()

@router.post("/receipts/process")
def process_receipt(receipt: Receipt):
    receipt_id = str(uuid.uuid4())
    storage.save(receipt_id, receipt)
    return {"id": receipt_id}


@router.get("/receipts/{receipt_id}/points")
def get_points(receipt_id: str):
    receipt = storage.get(receipt_id)

    if not receipt:
        raise HTTPException(status_code=404, detail="Receipt not found")

    points = calculate_points(receipt)

    return {"points": points}