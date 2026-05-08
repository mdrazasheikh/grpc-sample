FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY protos ./protos
RUN mkdir -p generated \
    && touch generated/__init__.py \
    && python -m grpc_tools.protoc \
      -I=./protos \
      --python_out=. \
      --grpc_python_out=. \
      ./protos/order.proto

COPY client ./client
COPY server ./server

EXPOSE 50051

CMD ["python", "server/app.py"]
