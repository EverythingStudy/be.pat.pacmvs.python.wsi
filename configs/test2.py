# -*-coding: utf-8 -*-
"""
开发环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'test2'
    DEBUG = True
    SERVER_PORT = 5000

    # Nacos基本配置 test
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.114:8848",
        'NAMESPACE': "467d32e4-daca-4a1a-93a3-198db7f0904f",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'test2-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://shengtong:shengtong@192.168.160.105:3306/TestPathlledics?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'staitech-cloud': 'mysql://shengtong:shengtong@192.168.160.105:3306/TestPathlledics?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = True

    MYSQL = {
        'HOST': '192.168.160.105:3306',
        'USER': 'shengtong',
        'PASSWORD': 'shengtong'
    }

    REDIS = {
        'host': '192.168.52.208',
        'port': 6379,
        'db': 2,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://192.168.52.208:6379/0"
    CELERY_RESULT_BACKEND = "redis://192.168.52.208:6379/0"
