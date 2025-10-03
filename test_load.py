import asyncio
import httpx

url = "http://127.0.0.1:8000/todos/1"
total_requests = 1000

async def fetch(client, i):
    try:
        r = await client.get(url)
        if r.status_code == 200:
            return True
        else:
            print(f"❌ Failed {i}: {r.status_code}")
            return False
    except Exception as e:
        print(f"⚠️ Error {i}: {e}")
        return False

async def main():
    success = 0
    async with httpx.AsyncClient() as client:
        tasks = [fetch(client, i) for i in range(total_requests)]
        results = await asyncio.gather(*tasks)
        success = sum(results)
    print(f"\n✅ Success: {success} | ❌ Failed: {total_requests - success}")

if __name__ == "__main__":
    asyncio.run(main())
