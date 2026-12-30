from pathlib import Path
from sqlmodel import create_engine, SQLModel, Session
from database.models import IncomeNotes, ExpenditureNotes, AverageIncome, AverageExpenditure

engine = create_engine("sqlite:///database/databaseExpense.sqlite")

def get_db():
    with Session(engine) as ses:
        yield ses