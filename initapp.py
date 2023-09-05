# -*-coding: utf-8 -*-
"""
从环境变量中读取当前配置
"""
import os
import importlib

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import redis
import pymysql

from common.hook import hook_init
from common.util import make_celery

import nacos
import yaml
from flask_apscheduler import APScheduler
import logging
import socket

# 获取环境变量中的IP
ip = os.getenv("localip")
if ip is None:
    # 获取当前主机在局域网中的IP  # 函数 gethostname() 返回当前正在执行 Python 的系统主机名
    ip = socket.gethostbyname(socket.gethostname())

print('ip:', ip)

pymysql.install_as_MySQLdb()

# 从环境变量中获取当前环境配置
env = os.environ.get('ENV')
print('ENV:', env)

profile = os.environ.get('PROFILE')
print('PROFILE:', profile)

env = profile

env_obj = importlib.import_module('configs.{}'.format(env))
if not env_obj:
    raise Exception('ENV not set!')

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages"))

# # r'/*' 是通配符，让本服务器所有的URL 都允许跨域请求
# CORS(app, resources=r'/*')   https://blog.csdn.net/lluozh2015/article/details/78553604
# 添加跨域允许配置
CORS(app, resources={r"*": {"origins": "*"}}, supports_credentials=True)

# 从object形式的配置初始化app
app.config.from_object(env_obj.Config)

"""
Nacos start: 从Nacos服务器拉取yml配置初始化app
"""
SERVER_ADDRESSES = app.config['NACOS']['SERVER_ADDRESSES']
NAMESPACE = app.config['NACOS']['NAMESPACE']
# 获取Nacos客户端工具，四个参数(Nacos服务器地址，命名空间，用户名，密码)
# 非验证模式 no auth mode
client = nacos.NacosClient(SERVER_ADDRESSES, namespace=NAMESPACE)
# 验证模式 auth mode
# client = nacos.NacosClient(SERVER_ADDRESSES, namespace=NAMESPACE, ak="{ak}", sk="{sk}")


# 组名
group = app.config['NACOS']['GROUP']
# 服务名称
SERVER_NAME = app.config['NACOS']['SERVICE_NAME']
# 注册服务实例
client.add_naming_instance(SERVER_NAME, ip, 5000)

# 定时任务
scheduler = APScheduler()


# 定时任务：发送给nacos进行健康检查(心跳)
@scheduler.task("interval", id='do_job_1', seconds=10)
def refresh_session():
    client.send_heartbeat(SERVER_NAME, ip, 5000)
    pass


scheduler.init_app(app=app)
scheduler.start()

# 关闭定时任务日志 shutdown apscheduler logging
# 为全局日志对象添加日志记录器
logger = logging.getLogger("apscheduler")
logger.setLevel(logging.ERROR)

# get config
data_id = app.config['NACOS']['DATA_ID']

# 加入异常捕获后启动非常慢
# try:
# 获取Nacos服务器端配置
file_content = client.get_config(data_id, group)

"""
读取本地yml文件
with open('Cps.yaml', 'r', encoding='utf-8') as f:
file_content = f.read()

将读取的字符串类型转化为字典或列表
data = yaml.load(open(file, 'r')，Loader=yaml.FullLoader)
loader 可以选择以下几种：
BaseLoader：仅加载最基本的YAML
SafeLoader：安全地加载YAML语言的子集。建议用于加载不受信任的输入。（safe_load）
FullLoader：加载完整的YAML语言。避免任意代码执行。这是当前（PyYAML 5.1）默认加载器调用yaml.load(input)（发出警告后）（full_load）
UnsafeLoader（也称为Loader向后兼容性）：原始的Loader代码，可以通过不受信任的数据输入轻松利用。
"""
# if file_content:
content = yaml.load(file_content, yaml.FullLoader)
# print(content)

# mysql
app.config['MYSQL']['HOST'] = content['mysql']['host']
app.config['MYSQL']['DB'] = content['mysql']['db']
app.config['MYSQL']['USER'] = content['mysql']['username']
app.config['MYSQL']['PASSWORD'] = content['mysql']['password']
app.config['MYSQL']['characterEncoding'] = content['mysql']['characterEncoding']
app.config['MYSQL']['useSSL'] = content['mysql']['useSSL']
app.config['MYSQL']['useUnicode'] = content['mysql']['useUnicode']
app.config['MYSQL']['serverTimezone'] = content['mysql']['serverTimezone']

# redis
app.config['REDIS']['host'] = content['redis']['host']
app.config['REDIS']['port'] = content['redis']['port']
app.config['REDIS']['db'] = content['redis']['db']
app.config['REDIS']['password'] = content['redis']['password']

# RabbitMQ
# content['rabbitmq']['host']
# content['rabbitmq']['port']
# content['rabbitmq']['username']
# content['rabbitmq']['password']
# content['rabbitmq']['listenerSimpleAcknowledgeMode']  # 手动提交消息
# content['rabbitmq']['listenerDirectAcknowledgeMode']  # 手动提交消息

# openSlide相关配置
content['openslide']['imgSize']  # 切割的图片像素
content['openslide']['imgType']  # 切割的图片类型

#

app.config['SQLALCHEMY_DATABASE_URI'] = content['SQLALCHEMY_DATABASE_URI']
app.config['SQLALCHEMY_BINDS'] = {
    content['redis']['db']: content['SQLALCHEMY_DATABASE_URI']
}

"""
Nacos end: 从Nacos服务器拉取yml配置初始化app
"""
# 从object形式的配置初始化app
# 消息队列
celery_app = make_celery(app)

# 初始化db
db = SQLAlchemy(app)

# redis
redis_cache = redis.Redis(host=app.config['REDIS']['host'],
                          port=app.config['REDIS']['port'],
                          db=app.config['REDIS']['db'],
                          password=app.config['REDIS']['password'])

# hook request
# hook_init(app)
