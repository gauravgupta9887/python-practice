import asyncio, time 

async def test_async_func(name, seconds):
    print(f"function {name} started")
    await asyncio.sleep(seconds)
    print(f"function {name} completed")
    return name 

async def main():
    start = time.perf_counter()

    results = await asyncio.gather(test_async_func("a",1), test_async_func("b",1), test_async_func("c",1))

    print(f"results: {results}, {round(time.perf_counter() - start)}")

asyncio.run(main())