from dotenv import load_dotenv
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib

load_dotenv()

user = os.getenv("FROM_EMAIL")
pwd = os.getenv('EMAIL_PASSWORD')
destinatario = user

smtp_server = os.getenv('smtp_server')
smtp_port = os.getenv('smtp_port')

msg = '''
    ESTE É UM EMAIL DE TESTE
'''

email = MIMEMultipart()
email['from'] = user
email['to'] = destinatario
email['subject'] = 'ESTE É UM E-MAIL DE TESTE'

email_body = MIMEText(msg,'plain')
email.attach(email_body)

with smtplib.SMTP(smtp_server,int(smtp_port)) as server:
    server.ehlo()
    server.starttls()
    server.login(user,pwd)
    server.send_message(email)
    print('EMAIL ENVIADO COM SUCESSO!')