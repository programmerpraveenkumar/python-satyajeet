from fastapi import FastAPI, Depends,HTTPException

app = FastAPI()

from dotenv import load_dotenv,find_dotenv
import os
from sqlalchemy.orm import Session
from sqlalchemy import text

from db import get_connection

load_dotenv()
app_name = os.getenv("APP_NAME")

@app.get("/")
def home():
    env_path = find_dotenv()
    return {"env_path":env_path,"message": "Hello from Azure Container Apps!","app_name":app_name}


@app.get("/db-test")
def db_test():
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT VERSION()")
            result = cursor.fetchone()
        return {
            "status": "connected",
            "mysql_version": result["VERSION()"]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        if connection:
            connection.close()


@app.get("/health")
def health():

    return {"status": "healthy"}
"""
az acr build --registry praveenfastapi2026 --image student-mcp:v1 .


az containerapp update \
  --name sathya-fastapi \
  --resource-group NetworkWatcherRG \
  --image praveenfastapi2026.azurecr.io/student-mcp:v1
"""