if __name__ == "__main__":
    import uvicorn

    """main is file name
    app is the veriable that holds the FastAPI application
    """

    uvicorn.run(app="main:app", port=5000, reload=True)
