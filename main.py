from fastapi import FastAPI 
from datetime import datetime
import uuid



app = FastAPI()
user_db = set()
message_db = []
@app.get('/')
async def root():
    return {
        'endpoints': {
            'POST /user': 'создайте юзера.',
            'GET /user': 'получает юзера.',
            'POST /messages': 'отправляет сообщение.',
            'GET /user/{username}': 'получает сообщение.'
        }
    }

@app.post('/user')
async def create_user(username: str):
    if not username.strip():
        print('Имя не может быть пустым.')
    if username in user_db:
        print('Такое имя уже существует.')
    user_db.add(username)
    return {'username': username}

@app.get('/user')
async def get_user():
    return [{'username': name}for name in user_db]

@app.post('/messages')
async def send_message(
    user_sender: str, 
    user_receiver: str,
    message: str
):
    if user_sender not in user_db:
        print('Такого отправителя не существует.')
    if user_receiver not in user_db:
        print('Такого получателя не существует.')
    new_message = {
        'id': str(uuid.uuid4()),
        'sender': user_sender,
        'receiver': user_receiver,
        'message': message,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    message_db.append(new_message)
    return new_message

@app.get('/user/{username}')
async def get_user_message(username: str):
    if username not in user_db:
        print('Пользователь не найден.')
    user_messages = [msg for msg in message_db if msg['receiver'] == username] # сложная структура, но надо запомнить
    return user_messages           