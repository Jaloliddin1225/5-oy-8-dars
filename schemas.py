from  typing import  Optional
from  pydantic import  BaseModel


class CategoryCreate(BaseModel):
    name:str


class CategoryResponse(CategoryCreate):
    id:int

    class Config:
        from_attributes = True


class NewsCreate(BaseModel):
    name:str
    description:str
    image:Optional[str] = None
    video:Optional[str] = None
    category_id:int


class NestedCategoryForNews(BaseModel):
    name:str

class NewsResponse(NewsCreate):
    id:int
    category:NestedCategoryForNews

    class Config:
        from_attributes = True


class NewsPartialUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None
    video: Optional[str] = None
    category_id: Optional[int] = None

class CategoryPartialUpdate(BaseModel):
    name: Optional[str] = None

class NewsDeleteResponse(BaseModel):
    message:str

class CategoryDeleteResponse(BaseModel):
    message:str



