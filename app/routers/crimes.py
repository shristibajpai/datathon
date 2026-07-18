from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Crime
from ..schemas import CrimeResponse

router = APIRouter(
    prefix="/crimes",
    tags=["Crimes"]
)

@router.get("/", response_model=list[CrimeResponse])
def get_all_crimes(db: Session = Depends(get_db)):
    try:
        crimes = db.query(Crime).all()
        return crimes
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))