
# Tech-News-Fetcher

Devops project of microservices application, which fetch news and show on website the unseen technology news


## MicroServices

The app is made from 3 microservices, all include Dockerfile and a docker compose who manage them all together and deploys the whole application.

The MicroServices are:
- **News Fetcher** - fetch news and publish them into Redis server
- **News Processor** - process the news fron the Redis, and saves to MongoDB only the technology news
- **News Frontend** - FASTAPI website with dino game while waiting for the news, and news page that shows the unseen news



## Deployment

To deploy this project, clone the project:

```bash
  git clone https://github.com/balzer313/Tech-News-Fetcher
```

go to project directory:

```bash
  cd final-app
```

run:

```bash
  sudo docker-compose up -d
```

And after that, all that left is to open some browser and search for:

```bash
  http://localhost:8000/
```
