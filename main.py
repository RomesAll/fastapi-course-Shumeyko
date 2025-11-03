from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse, StreamingResponse
import uvicorn

app = FastAPI()

@app.post('/files/upload')
def upload_file(up_file: UploadFile):
    file = up_file.file
    filename = up_file.filename
    with open(f"{filename}", "wb") as f:
        f.write(file.read())

@app.get('/file/download/file1')
async def download_file_1(file: str):
    return FileResponse(file)

def iterfile(filename: str):
    with open(filename, "rb") as file:
        while True:
            yield file.read(1024 * 1024)

@app.get('/file/download/file2')
async def download_file_2(file: str):
    return StreamingResponse(iterfile(file), media_type="video/mp4")
    

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)