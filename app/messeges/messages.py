from fastapi import HTTPException

class Product_Message:
    NOT_FOUND = "product not found."
    CREATED = "product created successfully."
    UPDATED = "product updated successfully."
    DELETED = "product deleted successfully."


    @staticmethod
    def raise_not_found():
        raise HTTPException(
            status_code=404, 
            detail=Product_Message.NOT_FOUND
        )