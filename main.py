from fastapi import FastAPI
from jobfeed.feed import search
import json 

app=FastAPI()

def load_jobs():
    with open("data/jobs.json","r",encoding="utf-8") as file:
        return json.load(file)
    

@app.get("/jobs")
def get_jobs(
    city:str|None =None,
    q: str|None =None,
    fresher_only:bool=True
):
    jobs=load_jobs()

    results=search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return results