import datetime
import json
import os
import time
from pymongo import MongoClient
from confluent_kafka import Consumer
from redis_connection import redis_conn

def run_consumer():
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
            item = json.loads(msg.value().decode('utf-8'))
            item_id = item.get("order_id")
            print(f"Received order: {item_id}")

            time.sleep(15)
            result = mongo_col.update_one(
                {"_id": item_id}, 
                {"$set": {"insertion_time": datetime.timezone()}}
            )    
            if result.modified_count > 0:
                print(f"Successfully updated order {item_id} to current time")
            else:
                print(f"Order {item_id} not found in MongoDB items")
            redis_conn.delete(item_id)
    except KeyboardInterrupt:
        Consumer.flush()
    return run_consumer


    