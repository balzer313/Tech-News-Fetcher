FROM python:3.10-slim-buster

WORKDIR /home/balzer/final-app/news-processor

COPY . .

RUN pip install -r requirements.txt

ENV LOG_FILE_NAME=logprocessor.log
ENV MONGO_URL=mongodb://final-app-mongodb-1
ENV MONGO_CLIENT=mydatabase
ENV MONGO_COLLECTION=news
ENV REDIS_HOST=redis
ENV REDIS_PORT=6379
ENV REDIS_CHANNEL=news_channel


CMD ["python", "./src/main.py"]