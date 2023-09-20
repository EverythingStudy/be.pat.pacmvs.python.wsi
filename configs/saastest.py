# -*-coding: utf-8 -*-
"""
测试环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'saastest'
    DEBUG = False
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.114:8848",
        'NAMESPACE': "301bbb5d-e3f9-4703-bb92-327d62eb1efd",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'saastest-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://root:123456@172.31.2.65:3306/patsaas?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'patsaas': 'mysql://root:123456@172.31.2.65:3306/patsaas?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '172.31.2.65:3306',
        'USER': 'root',
        'PASSWORD': '123456'
    }

    REDIS = {
        'host': '172.31.2.65',
        'port': 6379,
        'db': 0,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://172.31.2.65:6379/0"
    CELERY_RESULT_BACKEND = "redis://172.31.2.65:6379/0"
