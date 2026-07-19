from src.config import client

for model in client.models.list():
    print(model.name)