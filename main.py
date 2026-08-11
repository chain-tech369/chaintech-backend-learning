from fastapi import FastAPI
from app.routes.routes_products import router


app=FastAPI()

app.include_router(router)

@app.get("/")
def root():
    return {"message":"hello world"}