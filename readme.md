Expense Tracker API

REST API untuk mencatat dan memantau pemasukan serta pengeluaran menggunakan Python, FastAPI, dan SQLModel.

Tech Stack

- Python
- FastAPI
- SQLModel
- SQLite
- Git & GitHub

Features

Income

- Menambahkan catatan pemasukan.
- Menghitung rata-rata pemasukan.

Expenditure

- Mengelola catatan pengeluaran.
- Menghitung rata-rata pengeluaran.
- Menentukan status berdasarkan rata-rata pengeluaran:
  - "economical"
  - "wasteful"

Database

Menggunakan SQLite sebagai database dan SQLModel sebagai ORM untuk mengelola operasi database.

Tabel utama:

- "IncomeNotes"
- "ExpenditureNotes"
- "AverageIncome"
- "AverageExpenditure"

API Endpoints

Method| Endpoint| Description
POST| "/api/v1/income"| Menambahkan pemasukan
GET| "/api/v1/avg-income"| Menghitung rata-rata pemasukan
GET| "/api/v1/avg-expenditure"| Menghitung rata-rata pengeluaran

Installation

Clone repository:

git clone [REPOSITORY_URL]
cd [PROJECT_FOLDER]

Install dependencies:

pip install fastapi uvicorn sqlmodel

Run application:

uvicorn main:app --reload

API documentation:

http://127.0.0.1:8000/docs

Project Structure

project/
├── main.py
├── database/
│   ├── connect.py
│   ├── models.py
│   └── databaseExpense.sqlite
└── api/
    ├── income.py
    └── expenditure.py

Status

Completed — personal learning project.

Author

[M Revaliza Akbar </>]