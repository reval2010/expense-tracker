from fastapi import FastAPI
from routes import income, expenditure, average_income, average_expenditure

app = FastAPI()

app.include_router(income.router)
app.include_router(expenditure.router)
app.include_router(average_income.router)
app.include_router(average_expenditure.router)