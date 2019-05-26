from user.models import EmailVerify
import random
from django.core.mail import send_mail
from mysite.settings import EMAIL_FROM
def generate_str(str_length=6):
    random_str=""
    chars="0123456789abcdefghigklmnopqrstuvwxyzABCDEFGHIGKLMNOPQRSTUVWXYZ"
    for i in range(str_length):
        random_str+=chars[random.randint(0,len(chars))]
    return random_str
def send_email(email,type="register"):
    email_verify=EmailVerify()
    code=generate_str()
    email_verify.verifycode=code
    email_verify.email=email
    email_verify.send_type=type
    email_verify.save()
    email_title=""
    email_body=""
    if type=="register":
        email_title="注册激活链接"
        email_body="请点击下面链接激活：http://127.0.0.1:8000/active/{}".format(code)
        send_status=send_mail(email_title,email_body,EMAIL_FROM,[email])
        if send_status:
            pass
    elif type=="forget":
        email_title="找回密码链接"
        email_body="请点击下面链接找回密码：http://127.0.0.1:8000/reset/{}".format(code)
        send_status=send_mail(email_title,email_body,EMAIL_FROM,[email])
        if send_status:
            pass
    elif type=="updateemail":
        email_title="更改邮箱链接"
        email_body="接收到的邮箱验证码为: {}".format(code)
        print(email_body)
        send_status=send_mail(email_title,email_body,EMAIL_FROM,[email])
        if send_status:
            pass