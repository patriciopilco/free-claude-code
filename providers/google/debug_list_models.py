import os
import httpx

API_KEY = os.getenv("GOOGLE_API_KEY")
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/models"
headers = {"Authorization": f"Bearer {API_KEY}"}

async def main():
    async with httpx.AsyncClient() as client:
        resp = await client.get(BASE_URL, headers=headers)
        print(f"Status: {resp.status_code}")
        print(resp.text)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
