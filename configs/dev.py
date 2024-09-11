# -*-coding: utf-8 -*-
"""
开发环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'dev'
    DEBUG = False
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.224:8848",
        'NAMESPACE': "a62adac6-cf17-4802-bd5d-8232ad97cb4a",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'pvcmvsdev-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://shengtong:shengtong@192.168.52.224:3306/staitech-cloud?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'staitech-cloud': 'mysql://shengtong:shengtong@192.168.52.224:3306/staitech-cloud?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '127.0.0.1:3306',
        'USER': 'root',
        'PASSWORD': '123456'
    }

    REDIS = {
        'host': '127.0.0.1',
        'port': 6379,
        'db': 2,
        'password': '',
    }

    CELERY_BROKER_URL = "redis://127.0.0.1:6379/0"
    CELERY_RESULT_BACKEND = "redis://127.0.0.1:6379/0"
