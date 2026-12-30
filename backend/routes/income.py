from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlmodel import Session
from database.connect import get_db
from database.models import IncomeNotes

router = APIRouter()

class Data(BaseModel):
    income: int
    froom: str
    time: str
@router.post("/api/v1/income")
def income(data: Data, ses: Session = Depends(get_db)):
    income_notes = IncomeNotes(
        nominal = data.income,
        fromm = data.froom,
        times = data.time
    )
    try:
        ses.add(income_notes)
        ses.commit()
    except Exception as e:
        raise HTTPException(
            status_code = 500,
            detail = str(e)
        )
    else:
        return {
            "income": data.income,
            "from": data.froom,
            "time": data.time,
            "message": "Berhasil di simpan ke database"
        }