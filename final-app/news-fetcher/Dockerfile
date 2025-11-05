FROM python:3.10-slim-buster

WORKDIR /news-fetcher

COPY . .

RUN pip install -r requirements.txt

ENV REDIS_CHANNEL=news_channel
ENV LOG_FILE_NAME=logfetcher.log
ENV NEWS_API_KEY=0021a030e6aa452eb497ed385f437288
ENV REDIS_HOST=redis
ENV REDIS_PORT=6379

CMD ["python", "./src/main.py"]