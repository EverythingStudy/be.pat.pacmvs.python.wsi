# -*-coding: utf-8 -*-
"""
开发环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'pathmedics'
    DEBUG = False
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "10.10.4.13:8848",
        'NAMESPACE': "40438ad6-00f6-4524-8043-4e79819cccf0",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'pathmedics-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://shengtong:shengtong@10.10.4.13:3306/pathmedics?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'pathmedics': 'mysql://shengtong:shengtong@10.10.4.13:3306/pathmedics?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '10.10.4.13:3306',
        'USER': 'root',
        'PASSWORD': '123456'
    }

    REDIS = {
        'host': '172.31.2.201',
        'port': 6379,
        'db': 0,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://172.31.2.201:6379/0"
    CELERY_RESULT_BACKEND = "redis://172.31.2.201:6379/0"
