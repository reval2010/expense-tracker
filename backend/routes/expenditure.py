from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from database.models import ExpenditureNotes
from database.connect import get_db

router = APIRouter()


class Data(BaseModel):
    nominal: int
    to: str
    time: str
@router.post("/api/v1/expenditure")
def expend(data: Data, ses: Session = Depends(get_db)):
    expenditure = ExpenditureNotes(
        nominal = data.nominal,
        foor = data.to,
        times = data.time
    )
    try:
        ses.add(expenditure)
        ses.commit()
    except Exception as e:
        raise HTTPException(
            status_code = 500,
            detail = str(e)
        )
    else:
        return {
            "nominal": data.nominal,
            "to": data.to,
            "time": data.time
        }

