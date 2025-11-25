from models import agent 
from sqlmodel import Session, select
from fastapi import Depends, HTTPException


def add_report(name: str, hours: int, is_active: bool = True) -> None:
    report = Course(name=name, hours=hours, is_active=is_active)




# שימוש במודל Item שכתבנו קודם.
# Item הוא גם מודל הקלט (Pydantic).


def create_item(item: Item, db: Session = Depends(get_session)):
    """
    יוצר פריט חדש ושומר אותו בבסיס הנתונים.
    """
    # 1. יצירת מופע חדש (או שימוש במופע שקיבלנו כקלט)
    db_item = Item(name=item.name, price=item.price, description=item.description)
    
    # 2. הוספה לסשן
    db.add(db_item)
    
    # 3. שמירה
    db.commit()
    
    # 4. רענון כדי לקבל את ה-ID
    db.refresh(db_item)
    
    return db_item


