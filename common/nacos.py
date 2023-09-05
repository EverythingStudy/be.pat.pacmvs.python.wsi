# -*-coding: utf-8 -*-
"""
nacos相关工具
"""
import requests
import time

from common.file_cache import FILE_MEMORY_CACHE
from common.util import get_vagrant_ip

"""
import nacos
import threading


# Nacos start
# no auth mode
client = nacos.NacosClient(app.config['NACOS']['SERVER_ADDRESSES'], namespace= app.config['NACOS']['NAMESPACE'])
# auth mode
#client = nacos.NacosClient(SERVER_ADDRESSES, namespace=NAMESPACE, ak="{ak}", sk="{sk}")

# get config
data_id =app.config['NACOS']['DATA_ID']
group = app.config['NACOS']['GROUP']

#获取Nacos服务器端配置
print(client.get_config(data_id, group))

# 注册Nacos服务实例
client.add_naming_instance( app.config['NACOS']['SERVICE_NAME'] , "172.31.2.65", 5000, None, 1.0, "{}", False, True)

# 发送Nacos服务实例心跳
# client.send_heartbeat( app.config['NACOS']['SERVICE_NAME'] , "172.31.2.65", 5000 ,None, 1.0 , "{}")


# threading.Timer(5, service_beat).start()
threading.Timer(5,  client.send_heartbeat( app.config['NACOS']['SERVICE_NAME'] , "172.31.2.65", 5000 ,None, 1.0 , {"a": "c"}) ).start()
# Nacos end

"""


# nacos服务
def service_register():
    from initapp import app

    server_address = app.config['NACOS']['SERVER_ADDRESSES']
    serviceName = app.config['NACOS']['SERVICE_NAME']
    namespaceId = app.config['NACOS']['NAMESPACE']
    groupName = app.config['NACOS']['GROUP']
    port = str(app.config['SERVER_PORT'])
    ip = get_vagrant_ip()

    url = "http://" + server_address + "/nacos/v1/ns/instance?serviceName=" + serviceName + "&ip=" + ip + "&port=" + port + "&namespaceId=" + namespaceId + "&groupName=" + groupName
    res = requests.post(url)
    print("向nacos注册中心，发起服务注册请求，注册响应状态： {}".format(res.status_code))


# 服务检测
def service_beat():
    from initapp import app

    server_address = app.config['NACOS']['SERVER_ADDRESSES']
    serviceName = app.config['NACOS']['SERVICE_NAME']
    namespaceId = app.config['NACOS']['NAMESPACE']
    groupName = app.config['NACOS']['GROUP']
    port = str(app.config['SERVER_PORT'])
    ip = get_vagrant_ip()

    while True:
        url = "http://" + server_address + "/nacos/v1/ns/instance/beat?serviceName=" + serviceName + "&ip=" + ip + "&port=" + port + "&namespaceId=" + namespaceId + "&groupName=" + groupName
        res = requests.put(url)
        print("已注册服务，执行心跳服务，续期服务响应状态： {}".format(res.status_code))
        time.sleep(5)

