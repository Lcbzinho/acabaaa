import asyncio
import time

import httpx
from django.http import HttpResponse


async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/")
        print(r)

def http_call_sync():
    for num in range(1, 6):
        time.sleep(1)
        print(num)
    r = httpx.get("https://httpbin.org/")
    print(r)

async def async_view(request):
    lines = []
    for num in range(1, 6):
        await asyncio.sleep(1)
        lines.append(str(num))
    return HttpResponse("\n".join(lines), content_type="text/plain")

def sync_view(request):
    http_call_sync()
    return HttpResponse("Blocking HTTP request")