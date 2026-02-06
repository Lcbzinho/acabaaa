import time
import requests
from fastapi import FastAPI

app = FastAPI()


@app.get("/sync/")
def sync_view():
    for i in range(1, 6):
        print(i)
        time.sleep(1)
    response = requests.get("https://httpbin.org/")
    print(response)
    return {"status": "ok"}


@app.get("/async/")
async def async_view():
    import asyncio

    for i in range(1, 6):
        print(i)
        await asyncio.sleep(1)
    return {"status": "ok"}
