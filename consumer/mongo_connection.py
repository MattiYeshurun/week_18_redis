import json
import os
import time
from pymongo import MongoClient
from confluent_kafka import Consumer


mongo_client = MongoClient(os.getenv("MONGO_URL"))
db = mongo_client[os.getenv("DB_NAME")]
orders_col = db[os.getenv("ORDERS_COL")]

c = Consumer({
    'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS"),
    'group.id': 'kitchen-team',
    'auto.offset.reset': 'earliest'
})
c.subscribe([os.getenv("KAFKA_TOPIC")])

mongo_col = MongoClient(os.getenv("MONGO_URL"))[os.getenv("DB_NAME")][os.getenv("ORDERS_COL")]


try:
    while True:
        msg = c.poll(1.0)
        if msg is None: 
            continue
        if msg.error():
            print(f"Consumer error: {msg.error()}")
            continue
        order = json.loads(msg.value().decode('utf-8'))
        order_id = order.get("order_id")
        print(f"Received order: {order_id}")

        time.sleep(15)
        result = mongo_col.update_one(
            {"order_id": order_id}, 
            {"$set": {"status": "DELIVERED"}}
        )    
        if result.modified_count > 0:
            print(f"Successfully updated order {order_id} to DELIVERED")
        else:
            print(f"Order {order_id} not found in MongoDB or status already DELIVERED")
        redis_conn.delete(order_id)
except KeyboardInterrupt:
    