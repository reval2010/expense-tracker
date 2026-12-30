from sqlmodel import create_engine, SQLModel, Session
from database.models import IncomeNotes, ExpenditureNotes, AverageIncome, AverageExpenditure

engine = create_engine("sqlite:///databaseExpense.sqlite")
SQLModel.metadata.create_all(engine)


def get_db():
    with Session(engine) as ses:
        yield ses