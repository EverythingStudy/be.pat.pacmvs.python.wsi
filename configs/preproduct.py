# -*-coding: utf-8 -*-
"""
预生产环境
"""
from .base import ConfigBase


class Config(ConfigBase):
    ENV = 'preproduct'
    DEBUG = True
    SERVER_PORT = 5000

    # Nacos基本配置 test
    NACOS = {
        'SERVICE_NAME': 'python-staitech-openslide',
        'SERVER_ADDRESSES': "192.168.52.184:8848",
        'NAMESPACE': "e9c44a97-aa29-4b77-b3a4-958b68f7d4ba",
        'USERNAME': '',
        'PASSWORD': '',
        'DATA_ID': 'preproduct-python-staitech-openslide.yml',
        'GROUP': "DEFAULT_GROUP",
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = 'mysql://shengtong:shengtong@192.168.52.184:3306/pathmedics?charset=utf8mb4'
    SQLALCHEMY_BINDS = {
        'pathmedics': 'mysql://shengtong:shengtong@192.168.52.184:3306/pathmedics?charset=utf8mb4'
    }

    SQLALCHEMY_ECHO = True

    MYSQL = {
        'HOST': '192.168.52.184:3306',
        'USER': 'shengtong',
        'PASSWORD': 'shengtong'
    }

    REDIS = {
        'host': '192.168.52.184',
        'port': 6379,
        'db': 2,
        'password': 'shengtong',
    }

    CELERY_BROKER_URL = "redis://192.168.52.184:6379/2"
    CELERY_RESULT_BACKEND = "redis://192.168.52.184:6379/2"
