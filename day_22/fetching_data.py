import asyncio

async def fetch_orders():
    print("Fetching orders")
    await asyncio.sleep(5)
    print("1 Order fetched")
    return ["Order - 001"]

async def fetch_products():
    print("Fetching products")
    await asyncio.sleep(5)
    print("2 products fetched")
    return ["Apple", "Oranges"]

async def fetch_users():
    print("fetching users..")
    await asyncio.sleep(6)
    print("fetched 2 users..")
    return ["Saman", "Amal"]

async def main_synchronous():

    users = await fetch_users()
    products = await fetch_products()
    orders = await fetch_orders()
    print("Preparing your results...")
    print(users, products, orders)

async def main_asynchronous():
    task = asyncio.create_task(fetch_users())
    task2 = asyncio.create_task(fetch_orders())
    task3 = asyncio.create_task(fetch_products())

    result1 = await task
    result2 = await task2
    result3 = await task3
    print(result1,result2, result3)

async def main_asynchronous_with_gather():
    results = await asyncio.gather(fetch_users(), fetch_products(), fetch_orders())
    print(results)

asyncio.run(main_asynchronous_with_gather())

