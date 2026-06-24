from sqlalchemy import create_engine
from sqlalchemy.orm import Session,joinedload,selectinload
from config import DB_URL
from modules import  Department, Employee,Base

def create_department(session: Session, name: str , address: str) -> Department:
    deapartment = Department(
        name=name,
        address=address
    )
    session.add(deapartment)
    session.commit()
    return deapartment

def create_employees(
    session: Session,
    *full_names: str,
    department: Department,
) -> list[Employee]:
    employees = [
        Employee(
            full_name=full_name,
            department=department,
        )
        for full_name in full_names
    ]
    session.add_all(employees)
    session.commit()
    return employees

def fetch_departments(session: Session  )  :
    return session.query(Department).order_by(Department.id).all()

def fetch_employees_with_department(session: Session) :
    return (
        session.query(Employee).options(
            selectinload(Employee.department)
        ).order_by(Employee.id).all()
    )

def main():
    engine = create_engine(DB_URL, echo=False)
    Base.metadata.create_all(bind = engine)
    Base.metadata.create_all(bind=engine)
    with Session(bind=engine) as session:
        sales_dep = create_department(
            session=session,
            name='Sales',
            address = 'Sa'
        )
        it_dep = create_department(
            session=session,
            name='IT'
            ,address="Go"
        )

        create_employees(

            session=session,
            'Kate W',
            'Lama F',
            department=sales_dep
        )
        create_employees(
            session=session,
            'asd',
            'asdasd',
            department=it_dep

        )
        fetch_departments(session)
        fetch_employees_with_department(session)


if __name__ == '__main__':
    main()