from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select, func
from datetime import datetime as date
from pydantic import BaseModel
from database.models import ExpenditureNotes, AverageExpenditure
from database.connect import get_db

router = APIRouter()

@router.get("/api/v1/avg-expenditure")
def average_income(ses: Session = Depends(get_db)):
    query = select(ExpenditureNotes.nominal)
    try:
        result = ses.exec(query).all()
    except Exception as e:
        raise HTTPException(
            status_code = 500,
            detail = str(e)
        )
    else:
        if result:
            result = sum(result) / len(result)
        else:
            result = 0
        time = date.now()
        time_str = str(time)
        st = None
        if result > 200000:
            st = "wasteful"
        else:
            st = "economical"
        try:
            avg_expenditure = AverageExpenditure(
                average = result,
                times = time_str,
                status = st
            )
            ses.add(avg_expenditure)
            ses.commit()
        except Exception as e:
            raise HTTPException(
                status_code = 500,
                detail = str(e)
            )
        else:
            return {
                "average": result
            }