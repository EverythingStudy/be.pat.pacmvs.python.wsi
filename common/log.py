# -*-coding: utf-8 -*-
"""
logging
"""
import os
import socket
import logging
import traceback
from raven import Client
from logging.handlers import TimedRotatingFileHandler
import colorlog


def get_logger(logger_name, format=None):
    """
    获取logger
    :param filename:
    :return:
    """
    hostname = socket.gethostname()
    log_path = "/home/staitech/logs/python-staitech-openslide/"

    #判断日志目录是否存在，不存在则创建
    if not os.path.exists(log_path):
        os.makedirs(log_path)


    default_format = "%(asctime)s %(filename)s[line:%(lineno)d] %(levelname)s %(message)s"
    if not format:
        format = default_format

    logging.basicConfig(level=logging.DEBUG,
                        format=format,
                        datefmt='%a, %d %b %Y %H:%M:%S')

    # 格式
    formatter = logging.Formatter(format)
    logger = logging.getLogger(logger_name)
    logger.propagate = True  # 关闭打开默认console输出

    # 创建file handler
    filename = os.path.join(log_path, f'{logger_name}.{hostname}.log')
    file_handler = TimedRotatingFileHandler(filename=filename, when='D', interval=1)
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.DEBUG)

    logger.addHandler(file_handler)

    # add colorful handler
    handler = colorlog.StreamHandler()
    handler.setFormatter(colorlog.ColoredFormatter(
        '%(log_color)s%(asctime)s %(filename)s[line:%(lineno)d] %(levelname)s %(message)s',
        log_colors={
            'DEBUG': 'white',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'red,bg_white',
        })
    )

    logger.addHandler(handler)

    return logger


def report_capture():
    """捕获异常, 上报sentry"""
    from initapp import app

    debug_logger.error("report capture: {}".format(traceback.format_exc()))
    # 线上才上报sentry
    if not app.config['DEBUG']:
        sentry_client = Client(app.config['SENTRY'])
        try:
            sentry_client.captureException()
        except:
            debug_logger.error("sentry exception: {}".format(traceback.format_exc()))


debug_logger = get_logger('debug')
mns_debug_logger = get_logger('mns_debug')
event_logger = get_logger('event', '%(message)s')
bi_event_logger = get_logger('bi_event', '%(message)s')
