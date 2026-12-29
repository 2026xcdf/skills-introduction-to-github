import csv

import time
import uvicorn
from fastapi import FastAPI,Query
from pydantic import BaseModel
class Repo(BaseModel):
    项目名字: str|None=None
    项目名字: str|None=None
    项目星数: str|None=None
    项目链接: str|None=None
    作者主页: str|None=None
class RepoPage(BaseModel):
    total: int
    page: int
    size: int
    page_size: list[Repo]
app=FastAPI()
all_githubs=[]
page_size=[]
with open("github2.csv",'r',encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        all_githubs.append(row)
@app.get("/github")
async def get_github(page:int = Query(1,ge=1),size:int = Query(1,ge=1,le=100)):
    start=(page-1)*size
    end=start+size
    page_size=all_githubs[start:end]
    return {"total":len(all_githubs),"page":page,"size":size,"page_size":page_size}


if __name__=="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)