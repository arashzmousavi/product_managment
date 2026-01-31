from typing import List
from fastapi import FastAPI,Depends, HTTPException
from fastapi import status
from fastapi.responses import JSONResponse
from fastapi_swagger import patch_fastapi
from fastapi.middleware.cors import CORSMiddleware
from models import ProductModel
from schemas import ProductBaseSchema,ProductResponstSchema
from sqlalchemy.orm import Session
from database import get_db
 



app = FastAPI(docs_url=None,swagger_ui_oauth2_redirect_url=None)
patch_fastapi(app, docs_url="/swagger")


# Middleware

app.add_middleware(
  CORSMiddleware,
  allow_origins=["http://localhost:3000"],
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

# By objects

@app.get("/products", response_model=List[ProductResponstSchema])
def get_all_products(db: Session = Depends(get_db)):
    product_obj = db.query(ProductModel).all()

    return product_obj


@app.post("/products",response_model=ProductResponstSchema)
def create_product(item: ProductBaseSchema, db: Session = Depends(get_db)):
    product_obj = db.query(ProductModel).filter_by(barcode=item.barcode).first()

    if product_obj:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"detail": "Barcode already exists."}
        )
    
    data = item.model_dump()
    new_product = ProductModel(**data)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

# By ID

@app.get("/products/{item_id}",response_model=ProductResponstSchema)
def get_product(
    item_id = int,
    db: Session = Depends(get_db)
):
    product_obj = db.query(ProductModel).filter_by(id=item_id).first()

    if not product_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": "Product ID not found."}
        )
    
    return product_obj


@app.put("/products/{item_id}",response_model=ProductResponstSchema)
def update_product(
    item_id: int,
    obj: ProductBaseSchema,
    db: Session = Depends(get_db)
):
    product_obj = db.query(ProductModel).filter_by(id=item_id).first()

    if not product_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": "Product ID not found."}
        )

    updata_product = obj.model_dump(exclude_unset=True)
    db.query(ProductModel).filter_by(id=item_id).update(updata_product) # type: ignore
    db.commit()
    updated_product = db.query(ProductModel).filter_by(id=item_id).first()
    
    return updated_product


@app.delete("/products/{item_id}")
def delete_product(item_id: int, db: Session = Depends(get_db)):
    product_obj = db.query(ProductModel).filter_by(id=item_id).first()

    if not product_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": "Product ID not found."}
        )

    db.delete(product_obj)        
    db.commit()
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": "Product has been deleted."}
    )
