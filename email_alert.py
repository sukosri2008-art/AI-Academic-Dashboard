import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
def send_email(student_email,name,attendance,prediction):
    sender_email="your email@gmail.com"
    app_password="choy rxup sazj flrn"
    subject="Student Performance Alert"
    body=f"""
 Hello {name},
 Hope you are well.This is to inform you that Our team have noticed that your attendance or
 predicted score is below the required level . kindly improve your academic performance .
 If you have any issues regarding that feel free to open up with us . Or if you face any academic pressure tell us.
 We are with you {name}.
 Attendance : {attendance}
 Prediction:{prediction}

 Regards,
 Student Counsellor,
 Srija S S
 """
    msg = MIMEMultipart()
    msg["From"]=sender_email
    msg["To"]=student_email
    msg["Subject"]=subject
    msg.attach(MIMEText(body,"plain"))
    server=smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(sender_email,app_password)
    server.send_message(msg)
    server.quit()










    


    
