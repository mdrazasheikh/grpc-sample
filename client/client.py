import asyncio

import grpc

from generated import order_pb2
from generated import order_pb2_grpc


async def main():

    async with grpc.aio.insecure_channel(
        "localhost:50051"
    ) as channel:

        stub = order_pb2_grpc.OrderServiceStub(channel)

        order = await stub.CreateOrder(
            order_pb2.CreateOrderRequest(
                user_id="user-123",
                items=["pizza", "cola"]
            )
        )

        print("Created:", order)

        fetched = await stub.GetOrder(
            order_pb2.GetOrderRequest(
                order_id=order.order_id
            )
        )

        print("Fetched:", fetched)

        async for streamed_order in stub.StreamOrders(
            order_pb2.Empty()
        ):
            print("Stream:", streamed_order)


if __name__ == "__main__":
    asyncio.run(main())
