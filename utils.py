import httpx
from os import getenv
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = getenv("API_TOKEN")

headers = {"Authorization": f"Bearer {API_TOKEN}"}


def formatter(text):
    txt = text.split("\n")
    print(txt)
    return txt


async def send_data_api(lst):
    try:
        for i in lst:
            r = httpx.post(
                "https://api.todoist.com/api/v1/tasks/quick",
                data={"text": i},
                headers=headers,
            )
            if r.status_code == 200:
                print("Task has created")
            else:
                print("Not Done!")
    except Exception as e:
        print(e)
