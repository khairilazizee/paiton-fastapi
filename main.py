from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# to serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# to render templates, templates is the name of the folder
templates = Jinja2Templates(directory="templates")

posts: list[dict] = [
    {
        "id": 1,
        "title": "Hello World",
        "content": "This is my first post",
        "author": "John Doe",
        "created_at": "2023-01-01",
    },
    {
        "id": 2,
        "title": "Welcome to FastAPI",
        "content": "This is my second post",
        "author": "Jane Smith",
        "created_at": "2023-02-02",
    },
]

# response_class to show html tags, include in schema to hide from docs
@app.get("/", include_in_schema=False)
@app.get('/home', include_in_schema=False)
def home(request: Request):
    # how to send data to templates, use {"title": "Home", "posts": posts}
    return templates.TemplateResponse(request, "home.html", {"title": "Home", "posts": posts})

@app.get("/api/posts")
def get_posts():
    return posts

