from pathlib import  Path
import  shutil
from  sqlalchemy.ext.asyncio import  AsyncSession
from  sqlalchemy import  select
from  fastapi import  HTTPException,UploadFile
from  sqlalchemy.orm import  selectinload

from  schemas import  (CategoryCreate,CategoryResponse,NewsCreate,NewsResponse,NewsDeleteResponse,CategoryDeleteResponse)
from  models import  Category,News
from  database import  MEDIA_DIR

async  def create_category(category:CategoryCreate,db:AsyncSession) -> CategoryResponse:
    db_category =Category(**category.__dict__)
    db.add(db_category)
    await  db.commit()
    await  db.refresh(db_category)
    return  CategoryResponse.model_validate(db_category)

async  def  read_categories(db:AsyncSession)->list[CategoryResponse]:
    results = await  db.execute(select(Category))
    return  [CategoryResponse.model_validate(category) for category in results.scalars().all()]

async  def  read_category(category_id:int,db:AsyncSession) -> CategoryResponse:
    category = await  db.get(Category,category_id)
    if not category:
        raise HTTPException(status_code=404,detail='Category not found')
    return  CategoryResponse.model_validate(category)

async  def update_category(category_id:int, category:CategoryCreate, db:AsyncSession) ->CategoryResponse:
    db_category = await db.get(Category,category_id)
    if not db_category:
        raise  HTTPException(status_code=404,detail='Category not found')

    for attr,value in category.__dict__.items():
        setattr(db_category,attr,value)

    await  db.commit()
    await  db.refresh(db_category)
    return  CategoryResponse.model_validate(db_category)



async  def partial_update_category(category_id,category,db)->CategoryResponse:
    db_category = await db.get(Category, category_id)
    if not db_category:
        raise HTTPException(status_code=404, detail='Category not found')

    for attr, value in category.__dict__.items():
        if value:
         setattr(db_category, attr, value)

async  def  delete_category(category_id:int,db:AsyncSession) -> CategoryDeleteResponse:
    category = await  db.get(Category,category_id)
    if not category:
        raise HTTPException(status_code=404,detail='Category not found')

    await db.delete(category)
    await  db.commit()
    return  CategoryDeleteResponse(**{'message':'Category Succesfull deleted'})

# NEWS CRUD STARTED


async def  create_new(
        news:NewsCreate,
        db:AsyncSession,
        image:UploadFile = None,
        video:UploadFile = None
) ->NewsResponse:

    if image:
        image_extension = image.filename.split('.')[-1]
        if image_extension.lower() not in ['jpg','png','jpeg']:
            raise HTTPException(status_code=400,detail="Mol Bo'lmang😊")

    if video:
        video_extension = video.filename.split('.')[-1]
        if video_extension not in ['mov','mp4','avi']:
            raise HTTPException(status_code=400,detail="Mol Bo'lmang😊")




    db_news = News(**news.__dict__)
    db.add(db_news)
    await db.commit()
    await db.refresh(db_news)

    if image:
        image_path = Path(MEDIA_DIR) / f"new_{db_news.id}_image.{image_extension}"
        with image_path.open(mode="wb") as buffer:
            shutil.copyfileobj(image.file,buffer)

        db_news.image = str(image_path)


    if video:
        video_path = Path(MEDIA_DIR) / f'new_{db_news.id}_video.{video_extension}'
        with video_path.open(mode="rb") as buffer:
            shutil.copyfileobj(video.file,buffer)

        db_news.video = str(video_path)

    await db.commit()
    await  db.refresh(db_news)
    return NewsResponse.model_validate(db_news)





async def read_news(db:AsyncSession) ->list[NewsResponse]:
    results =  await db.execute(select(News).options(selectinload(News.category)))
    return [NewsResponse.model_validate(new) for new in results.scalars().all()]

async  def  read_new(new_id:int,db:AsyncSession) -> NewsResponse:
    new = await  db.get(Category,new_id)
    if not new:
        raise HTTPException(status_code=404,detail='New not found')
    return  NewsResponse.model_validate(new)

async  def update_new(new_id:int, new:NewsCreate, db:AsyncSession) ->NewsResponse:
    db_new = await db.get(News,new_id)
    if not db_new:
        raise  HTTPException(status_code=404,detail='New not found')

    for attr, value in new.__dict__.items():
        setattr(db_new, attr, value)

    await  db.commit()
    await  db.refresh(db_new)
    return NewsResponse.model_validate(db_new)


async  def partial_update_new(new_id,new,db)->NewsResponse:
    db_new = await db.get(News, new_id)
    if not db_new:
        raise HTTPException(status_code=404, detail='New not found')

    for attr, value in new.__dict__.items():
        if value:
         setattr(db_new, attr, value)

    await  db.commit()
    await  db.refresh(db_new)
    return NewsResponse.model_validate(db_new)



async  def  delete_new(new_id:int,db:AsyncSession) -> NewsDeleteResponse:
    new = await  db.get(News,new_id)
    if not new:
        raise HTTPException(status_code=404,detail='New not found')

    await db.delete(new)
    await  db.commit()

    return  NewsDeleteResponse(**{'message':'New deleted Succesfull'})




