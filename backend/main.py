from fastapi import FastAPI
from routes import income, expenditure, average_income

app = FastAPI()

app.include_router(income.router)
app.include_router(expenditure.router)
app.include_router(average_income.router)