# -*-coding: utf-8 -*-
"""
预生产环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'preprodsaas'
    DEBUG = False
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.180.131:8848",
        'NAMESPACE': "b9d9d54e-4660-4a29-837f-019909d49028",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'preprodsaas-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://root:123456@192.168.180.131:3306/patsaas?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'patsaas': 'mysql://root:123456@192.168.180.131:3306/patsaas?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '192.168.180.131:3306',
        'USER': 'root',
        'PASSWORD': '123456'
    }

    REDIS = {
        'host': '192.168.180.131',
        'port': 6379,
        'db': 0,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://192.168.180.131:6379/0"
    CELERY_RESULT_BACKEND = "redis://192.168.180.131:6379/0"
