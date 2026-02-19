import json
import os
import time
from confluent_kafka import Producer
from redis_connection import redis_conn
from dotenv import load_dotenv

load_dotenv()

producer = Producer({"bootstrap.servers": os.getenv("KAFKA_BOOTSTRAP_SERVERS")})

def load_json_file(filename):
    with open(filename, 'r') as f:
        return json.load(f)
    
data = load_json_file('/data/border_alerts.json')

def process_items(items_list: list):
    for order in items_list:
        if (data["weapons_count"] > 0 or
            data["distance_from_fence_m"] <= 50 or
            data["people_count"] >= 8 or
            data["vehicle_type"] == "truck"):

            data["priority"] = "urgent_queue"

        if((data["distance_from_fence_m"] <= 150 and data["people_count"] >= 4) or 
            data["vehicle_type"] == "jeep" and data["people_count"] >= 3):

            data["priority"] = "urgent_queue"

        else:
            data["priority"] = "normal_queue"
        
    if items_list: 
        redis_conn.insert_many([o.copy() for o in items_list])

    for item in items_list:
        kafka_msg = order.copy()
        kafka_msg.pop("_id", None)

        producer.produce(
            os.getenv("KAFKA_TOPIC"),
            json.dumps(item).encode('utf-8'),
 
        )
    
    producer.flush()
    return {"message": f"Successfully processed {len(items_list)} items"}


