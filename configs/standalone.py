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
    SQLALCHEMY_DATABASE_URI = 'mysql://root:123456@127.0.0.1:3306/patsaas_eye?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'patsaas_eye': 'mysql://root:123456@127.0.0.1:3306/patsaas_eye?charset=utf8mb4'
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
        'db': 0,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://127.0.0.1:6379/0"
    CELERY_RESULT_BACKEND = "redis://127.0.0.1:6379/0"
