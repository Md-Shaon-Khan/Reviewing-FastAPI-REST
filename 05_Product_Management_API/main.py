
from fastapi import FastAPI, HTTPException
from pydantic import (
    BaseModel,
    Field,
    field_validator,
    model_validator,
)
from typing import Annotated


app = FastAPI(title="Product Management API")


class Supplier(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50)]
    email: str


class Product(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50)]
    price: Annotated[float, Field(gt=0)]
    discount: Annotated[float, Field(ge=0, le=100)]
    quantity: Annotated[int, Field(ge=0)]
    category: str
    tags: list[str]
    supplier: Supplier

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Product name cannot be empty")

        return value

    @field_validator("category")
    @classmethod
    def validate_category(cls, value):
        allowed_categories = [
            "Electronics",
            "Clothing",
            "Books",
            "Food"
        ]

        value = value.strip().title()

        if value not in allowed_categories:
            raise ValueError("Invalid product category")

        return value

    @model_validator(mode="after")
    def validate_product(self):
        if self.discount > 0 and self.price <= 0:
            raise ValueError("Invalid price for discount")

        return self


class ProductUpdate(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50)] | None = None
    price: Annotated[float, Field(gt=0)] | None = None
    discount: Annotated[float, Field(ge=0, le=100)] | None = None
    quantity: Annotated[int, Field(ge=0)] | None = None
    category: str | None = None
    tags: list[str] | None = None
    supplier: Supplier | None = None


products = []
next_id = 1


@app.get("/")
def home():
    return {"message": "Welcome to Product Management API"}


@app.post("/products")
def create_product(product: Product):
    global next_id

    product_data = product.model_dump()
    product_data["id"] = next_id

    products.append(product_data)
    next_id += 1

    return {
        "message": "Product created successfully",
        "product": product_data
    }


@app.get("/products")
def get_products():
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@app.put("/products/{product_id}")
def update_product(product_id: int, update_data: ProductUpdate):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            updated_data = {
                key: value
                for key, value in product.items()
                if key != "id"
            }

            changes = update_data.model_dump(exclude_unset=True)
            updated_data.update(changes)

            validated_product = Product(**updated_data)

            products[index] = {
                "id": product_id,
                **validated_product.model_dump()
            }

            return {
                "message": "Product updated successfully",
                "product": products[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            deleted_product = products.pop(index)

            return {
                "message": "Product deleted successfully",
                "product": deleted_product
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@app.get("/search")
def search_products(category: str):
    result = []

    for product in products:
        if product["category"].lower() == category.lower():
            result.append(product)

    return result


@app.get("/products/{product_id}/price")
def calculate_price(product_id: int):
    for product in products:
        if product["id"] == product_id:
            final_price = product["price"] * (
                1 - product["discount"] / 100
            )

            return {
                "product_name": product["name"],
                "original_price": product["price"],
                "discount": product["discount"],
                "final_price": round(final_price, 2)
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )