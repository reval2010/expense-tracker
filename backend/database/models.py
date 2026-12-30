from sqlmodel import SQLModel, Field


class IncomeNotes(SQLModel, table=True):
    __tablename__ = "income_notes"
    id: int | None = Field(default=None, primary_key=True)
    nominal: int
    fromm: str
    times: str


class ExpenditureNotes(SQLModel, table=True):
    __tablename__ = "expenditure_notes"
    id: int | None = Field(default=None, primary_key=True)
    nominal: int
    foor: str
    times: str


class AverageIncome(SQLModel, table=True):
    __tablename__ = "average_income"
    id: int | None = Field(default=None, primary_key=True)
    average: float
    times: str

    
class AverageExpenditure(SQLModel, table=True):
    __tablename__ = "average_expenditure"
    id: int | None = Field(default=None, primary_key=True)
    average: float
    times: str
    status: str