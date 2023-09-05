# coding: utf-8
import sys
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import logging
import datetime
logger = logging.getLogger(__name__)


def init():
    logging.basicConfig(level=logging.DEBUG,
                        format='%(asctime)s %(filename)s[line:%(lineno)d] %(levelname)s %(message)s)',
                        datefmt='%a, %d %b %Y %H:%M:%S',
                        filename='mail.log',
                        filemode='a+')
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s [%(levelname)s] %(message)s')
    console.setFormatter(formatter)
    logging.getLogger('').addHandler(console)


def send_mail_util_ttls(receivers, subject='', html_msg='', attachments=None, **kwds):
    '''
    send mail
    '''
    ## use qq
    sender = kwds.get('sender','1111@qq.com')
    smtpserver = kwds.get('smtpserver','smtp.qq.com')
    username = kwds.get('username','1111@qq.com')
    password = kwds.get('password','dyhkhmopynsobfdg')

    logger.info('-----------------Start build SMTP obj-------------------')
    # ttls
    smtp = smtplib.SMTP_SSL(host=smtpserver, port=465)
    #logger.info('startttls')
    #smtp.starttls()

    logger.info('login')
    smtp.login(username, password)
    smtp.set_debuglevel(1)
    smtp.ehlo(smtpserver)

    entire_msg = MIMEMultipart()
    entire_msg['Subject'] = subject
    entire_msg['From'] = sender
    entire_msg['To'] = ';'.join(receivers)
    # add html msg
    msg = MIMEText(html_msg, 'html', 'utf-8')
    entire_msg.attach(msg)

    # add files
    if attachments:
        for filename in attachments:
            part = MIMEApplication(open(filename,'rb').read())
            part.add_header('Content-Disposition', 'attachment', filename=filename)
            entire_msg.attach(part)

    logger.info(msg)
    try:
        logger.info('start send mails')
        smtp.sendmail(sender, receivers, entire_msg.as_string())
        logger.info('success send')
        smtp.quit()
    except:
        import traceback
        logger.info(traceback.format_exc())

    logger.info('++++++++++++++++++++++finish++++++++++++++++++++++')


if __name__ == "__main__":
    send_mail_util_ttls(receivers=['liuliuliuke@gmail.com'], subject="test")
