# -*-coding: utf-8 -*-
"""
开发环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'public'
    DEBUG = True
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.119:8848",
        'NAMESPACE': "public",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'public-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://shengtong:shengtong@192.168.63.168:3306/pathmedics?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'staitech-cloud': 'mysql://shengtong:shengtong@192.168.63.168:3306/pathmedics?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '192.168.63.168:3306',
        'USER': 'shengtong',
        'PASSWORD': 'shengtong'
    }

    REDIS = {
        'host': '192.168.63.168',
        'port': 6379,
        'db': 2,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://192.168.63.168:6379/0"
    CELERY_RESULT_BACKEND = "redis://192.168.63.168:6379/0"
