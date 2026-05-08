# gRPC Order Service Sample

A production-style Python gRPC sample project demonstrating async gRPC services, unary RPCs, and server streaming.

## Features

- Async Python gRPC server
- Unary RPCs
- Server streaming RPCs
- Protocol Buffers
- Structured backend project layout
- Error handling with gRPC status codes

## Project Structure

```text
grpc-sample/
├── client/
│   └── client.py
├── protos/
│   └── order.proto
├── server/
│   ├── app.py
│   └── service.py
├── generated/
├── requirements.txt
└── README.md
```

## Install

```bash
pip install -r requirements.txt
```

## Generate gRPC Files

```bash
python -m grpc_tools.protoc \
  -I=./protos \
  --python_out=. \
  --grpc_python_out=. \
  ./protos/order.proto
```

## Run Server

```bash
python server/app.py
```

## Run Client

```bash
python client/client.py
```

## Docker

### Build image

```bash
docker build -t grpc-sample .
```

### Run server container

```bash
docker run --rm -p 50051:50051 grpc-sample
```

### Run with Docker Compose

Start server:

```bash
docker compose up server --build
```

Run client against server:

```bash
docker compose run --rm client
```

## RPC Methods

### CreateOrder
Creates a new order.

### GetOrder
Fetches an existing order.

### StreamOrders
Streams all orders from the server.

### HealthCheck
Simple service health endpoint.
