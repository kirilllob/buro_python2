import os
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib


load_dotenv()
msg = MIMEMultipart()
msg["From"] = os.getenv("FROM")
msg["To"] = os.getenv("TO")
msg["Subject"] = os.getenv("SUBJECT")
password = os.getenv("PASSWORD")

complited = ["2D игры на Construct3","Алгоритмы с муравьём","Мобильная разработка в Thunkable","Основы Python","Командная строка","WEB разработка","Git","Вёрстка для питониста","Api"]
in_progress = ["Python введение","ORM"]
time = "3 года"
text = f"Привет Мама, я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {', '.join(complited)}! Сейчас я работаю над модулями {', '.join(in_progress)}. Обучение мне нравится, я получил море знаний!"
if not complited:
    text = f"Привет Мама, я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {', '.join(in_progress)}. Пока что я улучшаю свои навыки и узнаю много нового!"

msg.attach(MIMEText(text, "plain"))

server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
server.login(msg["From"], password)
server.sendmail(msg["From"], msg["To"],msg.as_string())
server.quit()