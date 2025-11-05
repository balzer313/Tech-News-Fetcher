import redis
import logging
import pymongo
import os
import pickle
import time
import json

log_file_name = os.getenv('LOG_FILE_NAME')
logging.basicConfig(filename=log_file_name, level=logging.INFO)


mongo_url = os.getenv('MONGO_URL')
mongo_client = os.getenv('MONGO_CLIENT')
mongo_collection = os.getenv('MONGO_COLLECTION')
myclient = pymongo.MongoClient(mongo_url)
mydb = myclient[mongo_client]
my_collection = mydb[mongo_collection]


redis_host = os.getenv('REDIS_HOST')
redis_port = int(os.getenv('REDIS_PORT'))
redis_channel = os.getenv('REDIS_CHANNEL')
redis_conn = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)
p = redis_conn.pubsub()
p.subscribe(redis_channel)


def filter_tech(source) -> bool:
    if source["category"] == "technology": return True
    return False


def saved_in_db(source) -> bool:
    try:
        my_collection.insert_one(source)
        return True
    except Exception as error:
        raise Exception(error)
    

def sub_input_get_data(sub_input):
    return sub_input['data']


def get_dict_source(sub_input_data) -> dict:
    return json.loads(sub_input_data)


def start():
    while True:
        sub_input = p.get_message()

        if sub_input and sub_input['type'] == 'message':

            sub_input_data = sub_input_get_data(sub_input)
            source = get_dict_source(sub_input_data)

            print(source)
            logging.info(f"Source arrived: '{source}'")

            if filter_tech(source):

                if saved_in_db(source):
                    logging.info(f"'{source}' saved in DB!")

                else:
                    logging.error(f"Error saving '{source}' in DB")
        
            else:
                logging.debug(f"'{source}' isn't about technology")

        time.sleep(1)


if __name__=="__main__":
    start()
