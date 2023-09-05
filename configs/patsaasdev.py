# -*-coding: utf-8 -*-
"""
开发环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'patsaasdev'
    DEBUG = False
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.108:8848",
        'NAMESPACE': "9db07238-8e80-49f9-b665-5afa03e8d569",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'patsaasdev-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://root:123456@192.168.52.215:3306/patsaas?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'patsaas': 'mysql://root:123456@192.168.52.215:3306/patsaas?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '192.168.52.215:3306',
        'USER': 'root',
        'PASSWORD': '123456'
    }

    REDIS = {
        'host': '192.168.52.215',
        'port': 6379,
        'db': 0,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://192.168.52.215:6379/0"
    CELERY_RESULT_BACKEND = "redis://192.168.52.215:6379/0"
