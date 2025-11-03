from fastapi import FastAPI, BackgroundTasks
import uvicorn, asyncio, time

app = FastAPI()

async def async_task():
    await asyncio.sleep(5)
    print('Отправка email async_task')

def sync_task():
    time.sleep(5)
    print('Отправка email sync_task')

@app.get('/')
async def create_task(bg_task: BackgroundTasks):
    bg_task.add_task(async_task)
    return {'message': 'ok'}

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)