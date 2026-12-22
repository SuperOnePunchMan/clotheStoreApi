from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.cart import CartItem
from app.schemas.cart import CartItemCreate, CartItemUpdate
from app.models.product import Product


def get_cart(current_user, db: Session):
    """Working reference: return the current user's cart rows and item count."""
    items = db.query(CartItem).filter(CartItem.user_id == current_user.id).all()
    return {"items": items, "total_items": sum(item.quantity for item in items)}

def add_to_cart(payload:CartItemCreate,user,product_id:int, db: Session):
    """TODO: Add a product, merge duplicate rows, and enforce available stock."""
    try:
        user_id = user.get("id")

        product= db.query(Product).filter(Product.id==product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product Not Found")
        
        existing_item= db.query(CartItem).filter_by(user_id=user_id,
                                                    product_id=product_id).first()
    
        if existing_item:
            quantity = existing_item.quantity + payload.quantity
        quantity = payload.quantity
        if quantity > product.stock:
            raise HTTPException(status_code=400, detail="Not enough stock")
        
        db.commit()
        return existing_item
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    
    # TODO 1: Load active product; return 404 if missing.
    # TODO 2: Find existing user/product row and calculate resulting quantity.

    # TODO 3: Reject quantity above stock with 400; save and return row.
    raise HTTPException(status_code=501, detail="Not implemented")

def update_cart_item(item_id: int, payload:CartItemUpdate, current_user, db: Session):
    """TODO: Set quantity or remove owned row when quantity is zero."""
    try:
        update_cart= db.query(CartItem).filter(CartItem.id==item_id).first()
        if not update_cart:
            raise HTTPException(status_code=404, detail="Cart Item not found")
        cart_item= payload.model_dump(exclude_unset=True)
        for field, value in cart_item.items():
            setattr(update_cart,field,value)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    # TODO 1: Find item belonging to current user or return 404
    # TODO 2: Check requested amount against product stock; persist or delete.
    #raise HTTPException(status_code=501, detail="Not implemented")

def remove_cart_item(item_id: int, current_user, db: Session):
    """TODO: Remove one cart item belonging to the current user."""
    try:
        remove_item= db.query(CartItem).filter(CartItem.id==item_id).first()
        if not remove_item:
            raise HTTPException(status_code=404, detail="Cart Item Not Found")
        db.delete(remove_item)
        db.commit()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    # TODO 1: Find owned row, return 404 if absent, delete and commit.
    #raise HTTPException(status_code=501, detail="Not implemented")

def clear_cart(current_user, db: Session):
    """TODO: Delete all cart rows belonging to the current user."""
    # TODO 1: Delete user's rows and commit.
    raise HTTPException(status_code=501, detail="Not implemented")

