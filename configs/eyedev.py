# -*-coding: utf-8 -*-
"""
开发环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'eyedev'
    DEBUG = False
    SERVER_PORT = 5000

    # Nacos基本配置
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.108:8848",
        'NAMESPACE': "759db948-170d-496a-9505-e77d3381b736",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'eyedev-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://root:shengtongdev@172.31.2.101:3306/patsaas_eye?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'patsaas_eye': 'mysql://root:shengtongdev@172.31.2.101:3306/patsaas_eye?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = False

    MYSQL = {
        'HOST': '172.31.2.101:3306',
        'USER': 'root',
        'PASSWORD': 'shengtongdev'
    }

    REDIS = {
        'host': '172.31.2.101',
        'port': 6379,
        'db': 0,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://172.31.2.101:6379/0"
    CELERY_RESULT_BACKEND = "redis://172.31.2.101:6379/0"
