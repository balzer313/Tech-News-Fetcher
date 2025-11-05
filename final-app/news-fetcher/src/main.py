from newsapi import NewsApiClient
import time
import logging
import redis
import os
import json 

log_file_name = os.getenv('LOG_FILE_NAME')
logging.basicConfig(filename=log_file_name, level=logging.INFO)

news_api_key = os.getenv('NEWS_API_KEY')
newsapi = NewsApiClient(api_key=news_api_key)

redis_host = os.getenv('REDIS_HOST')
redis_port = int(os.getenv('REDIS_PORT'))
redis_channel = os.getenv('REDIS_CHANNEL')
redis_conn = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)


def send_sources_redis(sources):
    for source in sources["sources"]:
        dumped_source = json.dumps(source)
        num_subscribers = redis_conn.publish(redis_channel, dumped_source)


def fetch_news():
    sources = newsapi.get_sources()
    send_sources_redis(sources)
    logging.info(f"sent: {sources}")


while True:
    logging.info("fetching...")
    fetch_news()
    time.sleep(300)


