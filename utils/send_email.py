import smtplib
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


# server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
# server.login('', '')
# server.sendmail('', [''], '')
# server.quit()


def send_email(sender_address, receiver_address, subject, mail_content, attachments):
    sender_pass = 'password@123'

    # Setup the MIME
    msg = MIMEMultipart()
    msg['From'] = sender_address
    msg['To'] = receiver_address
    msg['Subject'] = subject

    msg.attach(MIMEText(mail_content, 'plain'))
    attach_file = open(attachments, 'rb')
    payload = MIMEBase('application', 'octet-stream')
    payload.set_payload(attach_file.read())
    encoders.encode_base64(payload)
    payload.add_header('Content-Disposition', 'attachment', filename=attachments)
    msg.attach(payload)

    # Create SMTP session to send email
    session = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    session.login(sender_address, sender_pass)
    text = msg.as_string()
    session.sendmail(sender_address, receiver_address, text)
    session.quit()
    print("Email sent successfully")
