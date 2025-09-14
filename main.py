from fastapi import FastAPI

app = FastAPI()


global_state = {
    "greeting_template": "Hello {}",
}


@app.get("/")
async def root():
    return {
        "message": global_state["greeting_template"].format("PyCon") 
    }
