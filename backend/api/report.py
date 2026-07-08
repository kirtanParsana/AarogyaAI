from fastapi import APIRouter

router = APIRouter(
    prefix="/report",
    tags=["Report"]
)

@router.post("/")
def generate_report():

    return {
        "message": "PDF report generated"
    }