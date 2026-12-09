import asyncio


async def say_hello(): #coroutine
    print("Hello world")

async def main():
    await say_hello()

asyncio.run(main()) #Creating the event loop and submitting coroutine function

