from model.base import Base
from typing import Optional, List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Message(Base):
    __tablename__ = "Message"

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(500))

    def __repr__(self) -> str:
        return f"Message(id={self.id!r}, text={self.text!r})"
    
    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}
