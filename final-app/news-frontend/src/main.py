from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uvicorn
from starlette.responses import FileResponse
import requests
import pymongo
import os


htmls_directory = os.getenv('HTMLS_DIRECTORY')
templates = Jinja2Templates(directory=htmls_directory)


mongo_url = os.getenv('MONGO_URL')
mongo_client = os.getenv('MONGO_CLIENT')
mongo_collection = os.getenv('MONGO_COLLECTION')
myclient = pymongo.MongoClient(mongo_url)
mydb = myclient[mongo_client]
my_collection = mydb[mongo_collection]


def get_sources_from_db():
    return my_collection.find_one_and_delete({})


def context_for_html(response, request: Request):
    if response:

        name = response["name"]
        description = response["description"]
        url = response["url"]
        context = {
            "request": request,
            "name": name,
            "description": description,
            "url": url}
    else:
        context = {"request": request}
    return context


def create_html(response, request):
    context = context_for_html(response, request)

    if response:

        return templates.TemplateResponse(
            "news.html",
            context
        )

    else:
        return templates.TemplateResponse(
            "no_news.html",
            context
        )
    

app = FastAPI()

@app.get("/")
async def root(request: Request):

    response = get_sources_from_db()
    html_response = create_html(response, request)
    return html_response


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)