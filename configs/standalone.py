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
        'SERVER_ADDRESSES': "172.31.2.99:8848",
        'NAMESPACE': "7d2b785e-156a-486c-afc1-d4939f13949e",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'eyetest-python-staitech-openslide.yml',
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
