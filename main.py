from fastapi import FastAPI

app = FastAPI()

# http://example.com/test

"""uv run main.py == python main.py (activate the virtual environment)
"""

@app.get("/")
async def handle_get_home():
    return "OK From Home route.", 200

@app.get("/test")
async def handle_get_test():
    return "OK From Test route.", 200
