from dotenv import load_dotenv
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib

load_dotenv()

#DADOS DE REMETENTE E DESTINATARIO
user = os.getenv("FROM_EMAIL")
pwd = os.getenv("EMAIL_PASSWORD")
destinatario = user

#CONFIGURAÇÃO SMTP
smtp_user = os.getenv("FROM_EMAIL")
smtp_server = os.getenv("smtp_server")
smtp_port = os.getenv("smtp_port")


nome = "YASMIN"
#MENSAGEM DE TEXTO
msg = f'''
    OLA, {nome},
    vOCE GOSTARIA DE VOLTAR A PARTICIPAR DO CURSO DE PYTHON?


    ATENCIOSAMENTE, JOSEKOSN
'''

#TRANSFORMAR MENSAGEM EM MIMEMULTIPART
mime_multipart = MIMEMultipart()
mime_multipart['from'] = user
mime_multipart['to'] = destinatario
mime_multipart['subject'] = 'Este é um email de teste!'

corpo_email = MIMEText(msg,'plain')
mime_multipart.attach(corpo_email)

with smtplib.SMTP(smtp_server,smtp_port) as server:
    server.ehlo()
    server.starttls()
    server.login(smtp_user,pwd)
    server.send_message(mime_multipart)
    print('Email enviado com sucesso!')