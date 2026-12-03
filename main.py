import asyncio
import aiohttp
import time

# Fetch cheyalsina URLs
URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3",
    "https://jsonplaceholder.typicode.com/posts/4",
    "https://jsonplaceholder.typicode.com/posts/5",
]

async def fetch(session, url):
    """Oka URL nundi data fetch cheyadam"""
    print(f"Fetching: {url}")
    async with session.get(url) as response:
        data = await response.json()
        print(f"Done: {url} -> Title: {data['title'][:30]}...")
        return data

async def main():
    start = time.time()

    # Okesari anni URLs fetch cheyadam - Idi asyncio power!
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in URLS]
        results = await asyncio.gather(*tasks)

    print(f"\nTotal {len(results)} URLs fetched!")
    print(f"Total Time: {time.time() - start:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())
