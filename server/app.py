import asyncio

import grpc

from generated import order_pb2_grpc
from server.service import OrderService


async def serve():

    server = grpc.aio.server()

    order_pb2_grpc.add_OrderServiceServicer_to_server(
        OrderService(),
        server
    )

    server.add_insecure_port("[::]:50051")

    print("gRPC server started on port 50051")

    await server.start()
    await server.wait_for_termination()


if __name__ == "__main__":
    asyncio.run(serve())
