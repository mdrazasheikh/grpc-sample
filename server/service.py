import asyncio
import uuid

import grpc

from generated import order_pb2
from generated import order_pb2_grpc


orders = {}


class OrderService(order_pb2_grpc.OrderServiceServicer):

    async def CreateOrder(self, request, context):

        order_id = str(uuid.uuid4())

        order = {
            "order_id": order_id,
            "user_id": request.user_id,
            "items": list(request.items),
            "status": "CREATED"
        }

        orders[order_id] = order

        return order_pb2.OrderResponse(**order)

    async def GetOrder(self, request, context):

        order = orders.get(request.order_id)

        if not order:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Order not found")

            return order_pb2.OrderResponse()

        return order_pb2.OrderResponse(**order)

    async def StreamOrders(self, request, context):

        for order in orders.values():
            await asyncio.sleep(1)
            yield order_pb2.OrderResponse(**order)

    async def HealthCheck(self, request, context):

        return order_pb2.HealthResponse(
            status="OK"
        )
