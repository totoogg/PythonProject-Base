from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from modules import Base


class Department(Base):
    name = Column(String)
    address = Column(String)

    employees = relationship(
        "Employee",
        back_populates="department",
        uselist=True,
    )