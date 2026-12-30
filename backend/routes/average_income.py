from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select, func
from datetime import datetime as date
from pydantic import BaseModel
from database.models import IncomeNotes, AverageIncome
from database.connect import get_db

router = APIRouter()

@router.get("/api/v1/avg-income")
def average_income(ses: Session = Depends(get_db)):
    query = select(IncomeNotes.nominal)
    try:
        result = ses.exec(query).all()
        
        print("DATA INCOME:", result)
        print("JUMLAH DATA:", len(result))
        print("TOTAL NOMINAL:", sum(result) if result else 0)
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
        try:
            avg_income = AverageIncome(
                average = result,
                times = time_str
            )
            ses.add(avg_income)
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