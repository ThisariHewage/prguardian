from fastapi import APIRouter, Request

router = APIRouter()

@router.post("/github/webhook")
async def github_webhook(request: Request):

    payload = await request.json()

    event = request.headers.get("X-GitHub-Event")

    if event == "pull_request":

        action = payload.get("action")

        if action in ["opened", "synchronize", "reopened"]:

            pr = payload["pull_request"]

            print("PR Title:", pr["title"])
            print("PR Number:", pr["number"])

    return {"received": True}