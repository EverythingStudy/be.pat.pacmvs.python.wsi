# -*-coding: utf-8 -*-
"""
项目入口
直接启动:
    ENV=dev python main.py
uwsgi启动:
    uwsgi --http :9999 --wsgi-file main.py --gevent 100 --env ENV=dev
"""

from initapp import app as application
#from common.util import import_all_handlers
#from common.nacos import service_register, service_beat
#import threading

# 此处导入所有handlers, 没在initapp里操作以避免循环引用
#import_all_handlers('handlers/api', "handlers.api")
from handlers.api import image

"""
Nacos心跳
"""
# def timer_service_beat():
#     # 5秒以后，异步执行service_beat()方法
#     threading.Timer(5, service_beat).start()
# 
#
# service_register()
#
# timer_service_beat()

# flask用uwsgi启动部署后报500
# https://blog.csdn.net/yangjiajia123456/article/details/125809907
if __name__ == '__main__':
    # 取参数 python main.py --profile=dev --model=3331
    # 取参数 python main.py --profile=test --model=3331
    # parser = argparse.ArgumentParser(description='manual to this script')
    # parser.add_argument('--profile', type=str, default='dev')
    # parser.add_argument('--model', type=str, default=None)
    # args = parser.parse_args()
    # print("--profile",args.profile, type(args.profile))
    # print('--model',args.model, type(args.model))

    # 发布http服务，并且注册到nocos
    #service_register()
    # Nacos心跳
    #timer_service_beat();
    #application.run(host="0.0.0.0", port=5555, debug=application.config['DEBUG'])
    #application.run(debug=application.config['DEBUG'])
    #application.run(host="0.0.0.0", port=5000, debug=application.config['DEBUG'])
    application.run(debug=False)

