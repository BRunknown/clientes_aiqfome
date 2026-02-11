# adicionar os tipos adequados
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr


class ProductReviewSchema(BaseModel):
    review_id: int
    product_id: int
    customer_id: int
    customer_product_score: int
    customer_product_comment: str
    review_date: datetime


class ProductSchema(BaseModel):
    product_id: int
    product_title: str
    product_images_ids: List[int]
    product_price: float
    product_reviews: List[ProductReviewSchema]


class CustomerSchema(BaseModel):
    name: str
    email: EmailStr
    password: str
    favorite_products: Optional[List[ProductSchema]] = None


class CustomerPublic(BaseModel):
    name: str
    email: EmailStr

class CustomerList(BaseModel):
    ...