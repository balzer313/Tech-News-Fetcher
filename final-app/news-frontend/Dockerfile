FROM python:3.10-slim-buster

WORKDIR /home/balzer/final-app/news-frontend

COPY . .

RUN pip install -r requirements.txt

EXPOSE 8000

ENV HTMLS_DIRECTORY=./templates
ENV MONGO_URL=mongodb://final-app-mongodb-1
ENV MONGO_CLIENT=mydatabase
ENV MONGO_COLLECTION=news

CMD ["python", "./src/main.py"]