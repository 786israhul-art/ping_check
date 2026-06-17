@app.post("/urls")
def add_url(request: UrlRequest):

    new_url = URL(
        url=request.url
    )

    db.add(new_url)

    db.commit()

    return {"message":"URL Added"}