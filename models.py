from  typing import  Optional
from  sqlalchemy.orm import  Mapped,mapped_column,relationship
from  sqlalchemy import  String,ForeignKey

from  database import  Base


class Category(Base):
    __tablename__ = "categories"
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(250))

    news:Mapped[list["News"]] = relationship("News",back_populates='category')



class News(Base):
    __tablename__ = 'news'
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(200))
    description:Mapped[str] = mapped_column(String(200))
    image:Mapped[Optional[str]] = mapped_column(nullable=True)
    video:Mapped[Optional[str]] = mapped_column(nullable=True)
    category_id:Mapped[int] = mapped_column(ForeignKey('categories.id'))

    category:Mapped["Category"] = relationship("Category",back_populates='news')




