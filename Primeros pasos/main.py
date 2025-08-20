from typing import Union

from fastapi import FastAPI, Body, HTTPException

app = FastAPI()

BLOG_POSTS = [
    {"id": 1, "title": "Hola FastAPI", "content": "Mi primer post"},
    {"id": 2, "title": "Segundo post", "content": "Contenido de ejemplo"},
]

# @app.get("/")
# def read_root():
#     return {"Hello": "World Ricardo"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}



@app.get("/")
def home():
    return {"message": "Bienvenido a Mini Blog 👋"}

@app.get("/posts")
def list_posts(q: str | None = None):
    if q:
        return {"data": [p for p in BLOG_POSTS if q.lower() in p["title"].lower()]}
    return {"data": BLOG_POSTS}

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    for p in BLOG_POSTS:
        if p["id"] == post_id:
            return {"data": p}
    raise HTTPException(status_code=404, detail="Post no encontrado")

@app.post("/posts")
def create_post(post: dict = Body(...)):
    if "title" not in post or "content" not in post:
        return {"error": "title y content son requeridos"}
    if not str(post["title"]).strip():
        return {"error": "title no puede estar vacío"}
    new_id = (BLOG_POSTS[-1]["id"] + 1) if BLOG_POSTS else 1
    new_post = {"id": new_id, "title": post["title"], "content": post["content"]}
    BLOG_POSTS.append(new_post)
    return {"message": "Post creado", "data": new_post}

@app.put("/posts/{post_id}")
def update_post(post_id: int, data: dict = Body(...)):
    for p in BLOG_POSTS:
        if p["id"] == post_id:
            if "title" in data: p["title"] = data["title"]
            if "content" in data: p["content"] = data["content"]
            return {"message": "Post actualizado", "data": p}
    raise HTTPException(status_code=404, detail="Post no encontrado")

@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int):
    for i, p in enumerate(BLOG_POSTS):
        if p["id"] == post_id:
            BLOG_POSTS.pop(i)
            return
    raise HTTPException(status_code=404, detail="Post no encontrado")