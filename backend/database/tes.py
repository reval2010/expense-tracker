from connect import get_db
from database.models import IncomeNotes
from database.connect import get_db
from sqlmodel import select, Session

def ss(ses: Session = Depends(get_db)):
    query = select(IncomeNotes)
    data = ses.exec(query).all()

    print(data)
ss()