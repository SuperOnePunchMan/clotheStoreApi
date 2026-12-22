from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductBase, ProductUpdate

def list_products(db: Session, category=None, size=None, color=None, min_price=None, max_price=None, search=None, limit=20, offset=0):
    """Working public catalog list; add optional filters and pagination behavior."""
    product=db.query(Product).filter_by(is_active=True)
    if category:
        product=product.filter(Product.category== category)
    if size:
        product=product.filter(Product.size==size)
    if color:
        product=product.filter(Product.color==color)
    if min_price:
        product=product.filter(Product.price >= min_price)
    if max_price:
        product=product.filter(Product.price <= max_price)
    item = product.offset(offset).limit(limit).all()
    return item
    # TODO extension: apply category, size, color, price-range, and search filters.
def get_product(product_id: int, db: Session):
    product = db.query(Product).filter(Product.id == product_id, Product.is_active.is_(True)).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

def create_product(payload:ProductBase, db: Session):
    """TODO: Create an active catalog product from validated admin input."""
    try:
        new_product=Product(
            name= payload.name,
            description= payload.description,
            price= payload.price,
            category= payload.category,
            size= payload.size,
            color=payload.color,
            stock_quantity=payload.stock_quantity
        )
        print(new_product)
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    # TODO 1: M#ap payload fields to Product; add, commit, refresh, and return.
    #raise HTTPException(status_code=501, detail="Not implemented")

def update_product(product_id: int, payload:ProductUpdate, db: Session):
    """TODO: Apply supplied fields to an existing product."""
    try:
        update_product= db.query(Product).filter(Product.id==product_id).first()
        if not update_product:
            raise HTTPException(status_code=404, detail="Product not found")
        print(update_product)
        produzt= payload.model_dump(exclude_unset=True)
        for field, value in produzt.items():
            setattr(update_product,field,value)
        db.commit()
        db.refresh(update_product)

        return update_product
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    # TODO 1: Find active product or return 404.
    # TODO 2: Apply only explicitly provided fields; commit and refresh.
    #raise HTTPException(status_code=501, detail="Not implemented")

def delete_product(product_id: int, db: Session):
    """TODO: Soft-delete product by setting is_active=False."""
    try:
        remove_product= db.query(Product).filter(Product.id==product_id).first()
        if not remove_product:
            raise HTTPException(status=404, detail="Product not Found!")
        db.delete(remove_product)
        db.commit()
        return remove_product
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    # TODO 1: Find product or return 404; set inactive and commit.
    #raise HTTPException(status_code=501, detail="Not implemented")
