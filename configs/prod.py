# -*-coding: utf-8 -*-
"""
生产环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'prod'
    DEBUG = True
    SERVER_PORT = 5000

    # Nacos基本配置 test
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.119:8848",
        'NAMESPACE': "5eca5d29-0b00-4305-9e6f-a4cd5b471f74",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'prod-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://root:Ww6xyR8WNX5z2vx@192.168.52.122:3306/staitech-cloud?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'staitech-cloud': 'mysql://root:Ww6xyR8WNX5z2vx@192.168.52.122:3306/staitech-cloud?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = True

    MYSQL = {
        'HOST': '192.168.52.122:3306',
        'USER': 'root',
        'PASSWORD': 'Ww6xyR8WNX5z2vx'
    }

    REDIS = {
        'host': '192.168.52.123',
        'port': 6379,
        'db': 2,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://192.168.52.123:6379/0"
    CELERY_RESULT_BACKEND = "redis://192.168.52.123:6379/0"
