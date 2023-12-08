# -*-coding: utf-8 -*-
"""
开发环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'standalone'
    DEBUG = False
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "127.0.0.1:8848",
        'NAMESPACE': "standalone",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'standalone-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = ''
    SQLALCHEMY_BINDS = {
        '': ''
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '',
        'USER': '',
        'PASSWORD': ''
    }

    REDIS = {
        'host': '',
        'port': None,
        'db': None,
        'password': '',
    }

    CELERY_BROKER_URL = ''
    CELERY_RESULT_BACKEND = ''
