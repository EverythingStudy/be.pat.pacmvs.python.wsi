# -*-coding: utf-8 -*-
"""
相关工具
"""
import functools
import os
import socket
import datetime
import importlib
import random
import string
import json

from bs4 import BeautifulSoup
import flask

from celery import Celery
from .error import CME


def cent_to_yuan(cent):
    return "%.2f" % (cent / 100)


def gen_random_nums_string(length: int) -> str:
    return "".join([random.choice(string.digits) for _ in range(length)])


def rand_salt(length=8):
    """
    随机生成长度为length的字符串
    :return:
    """
    return "".join(
        [random.choice(string.digits + string.ascii_lowercase + string.ascii_uppercase) for _ in range(length)])


def rand_num_str(length=6):
    return "".join([random.choice(string.digits) for _ in range(length)])


def get_client_ip():
    return flask.request.remote_addr


def json_response(code=0, msg='', data=None):
    if not isinstance(code, CME):
        code_instance = CME.from_code(code)
    else:
        code_instance = code

    if not msg:
        msg = code_instance.desc
    if data is not None:
        return flask.jsonify(code=code_instance.value[0], msg=msg, data=data)
    else:
        return flask.jsonify(code=code_instance.value[0], msg=msg)


def get_argument(name, default=None):
    """从flask.request中解析参数"""

    # 1. 先从flask.request.json解析
    json_data = None
    try:
        json_data = flask.request.json
    except:
        pass
    if json_data and name in json_data:
        return json_data.get(name)

    # 2. 以上没解析到, 则尝试从flask.request.args解析
    args_data = None
    try:
        args_data = flask.request.args
    except:
        pass
    if args_data and name in args_data:
        return flask.request.args.get(name)

    # 3. 以上没解析到, 则尝试从flask.request.form解析
    form_data = None
    try:
        form_data = flask.request.form
    except:
        pass
    if form_data and name in form_data:
        return form_data.get(name)

    # 4. 以上没解析到,有default
    if default is not None:
        return default

    return


def get_arguments(default=None):
    """从flask.request中解析参数"""

    # 1. 先从flask.request.json解析
    json_data = {}
    try:
        json_data = flask.request.json
    except:
        pass
    if len(json_data) > 0:
        return json_data

    # 2. 以上没解析到, 则尝试从flask.request.args解析
    args_data = {}
    try:
        args_data = flask.request.args
    except:
        pass
    if len(args_data) > 0:
        return args_data

    # 3. 以上没解析到, 则尝试从flask.request.form解析
    form_data = {}
    try:
        form_data = flask.request.form
    except:
        pass
    if len(form_data) > 0:
        return form_data

    # 4. 以上没解析到,有default
    if default is not None:
        return default

    return


def get_argument_from_header(name, default=None):
    """从flask.request.headers中解析参数"""
    headers = flask.request.headers
    return headers.get(name, default)


def get_query_filters():
    query = get_argument("queryFilters")
    if not query:
        return {}

    if isinstance(query, dict):
        return query

    return json.loads(query)


def get_channel():
    from initapp import app
    return get_argument_from_header(app.config["CHANNEL_HEADER_NAME"], app.config["DEFAULT_CHANNEL"]).strip()


def get_modules(package="."):
    """
    获取包名下所有非__init__的模块名
    """
    modules = []
    files = os.listdir(package)

    for _ in files:
        if not _.startswith("__"):
            name, ext = os.path.splitext(_)
            modules.append(name)

    return modules


def import_all_handlers(path="handlers/api", module="handlers.api"):
    """
    导入handlers下的所有module,触发flaskDe的更新app.url_map
    """
    for _ in ['{}.{}'.format(module, _) for _ in get_modules(path) if not _.startswith('.')]:
        print("import_all_handlers: %s" % _)
        importlib.import_module(_)


def import_all_models(path="models"):
    """
    导入models下的所有module
    """
    for _ in ['models.{}'.format(_) for _ in get_modules(path) if not _.startswith('.')]:
        print("import_all_models: %s" % _)
        importlib.import_module(_)


def dt_to_str(dt):
    """datetime转ymdhms展示"""
    return dt.strftime('%Y-%m-%d %H:%M:%S')


def get_now_str():
    return datetime.datetime.now().strftime('%Y%m%d%H%M%S')


class OSSClient(object):
    """
    上传文件到阿里云OSS: https://help.aliyun.com/document_detail/88426.html
    """

    def __init__(self, bucket_name, endpoint, key, secret, **kwargs):
        """
        初始化上传客户端
        :param access_key:
        :param access_key_secret:
        :param bucket_name:
        :param endpoint:
        """
        import oss2
        self.access_key_id = key
        self.access_key_secret = secret
        self.bucket_name = bucket_name
        self.endpoint = endpoint

        auth = oss2.Auth(self.access_key_id, self.access_key_secret)
        bucket = oss2.Bucket(auth, endpoint, bucket_name)
        self._bucket = bucket

    def upload_local_file(self, oss_key, local_file_path):
        """
        上传本地文件到阿里云OSS
        :param oss_key:
        :param local_file_path:
        :return:
        """
        resp = self._bucket.put_object_from_file(oss_key, local_file_path)
        if resp.status != 200:
            raise Exception('Upload Exception')

    def upload_bytes(self, oss_key, content):
        """
        上传本地文件到阿里云OSS
        :param oss_key:
        :param content:
        :return:
        """
        resp = self._bucket.put_object(oss_key, content)
        if resp.status != 200:
            raise Exception('Upload Exception')

    def get_url(self, oss_key, expires=12 * 3600):
        """
        获取资源的临时访问url,默认12小时后失效
        :param oss_key:
        :param expires:
        :return:
        """
        return self._bucket.sign_url('GET', oss_key, expires)


class PhoneFormatVerify(object):
    """
    手机号格式验证器
    当前支持号段: 13[0-9], 14[0-9], 15[0-9], 17[0-9], 18[0-9], 19[0-9]
    """

    @classmethod
    def verify(cls, phone):

        if not phone or not isinstance(phone, str) or len(phone) != 11:
            return False

        # 有任何一个字符不为数字
        if not all(map(lambda _: _.isdigit(), phone)):
            return False

        if phone[0] != '1' or phone[1] not in ('3', '4', '5', '6', '7', '8', '9'):
            return False

        return True


def get_today_remaing_seconds():
    """
    获取今天还有多少时间就结束了
    :return:
    """
    now = datetime.datetime.now()
    return 60 * 60 * 24 - (now - now.replace(hour=0, minute=0, second=0, microsecond=0)).seconds


def get_tomorrow_dt():
    """
    获取明天datetime数据
    :return:
    """
    now = datetime.datetime.now()
    return now.replace(hour=0, minute=0, second=0, microsecond=0) + datetime.timedelta(days=1)


def get_next_hour_dt():
    """
    获取下个小时的datetime数据
    :return:
    """
    now = datetime.datetime.now()
    return now.replace(minute=0, second=0, microsecond=0) + datetime.timedelta(hours=1)


def check_intra_api_key(func):
    """
    验证INTRA调用是有有合法的APIKEY
    :param func:
    :return:
    """
    from initapp import app
    api_key = app.config['API_KEYS']['INTRA']

    @functools.wraps
    def check_core():
        key = get_argument_from_header('APIKEY', '')
        if not key or key != api_key:
            return json_response(CME.UNAUTHORIZED_CALL)
        result = func()
        return result

    return check_core


def check_crm_api_key(func):
    """
    验证CRM调用是有有合法的APIKEY
    :param func:
    :return:
    """
    from initapp import app
    api_key = app.config['API_KEYS']['CRM']

    @functools.wraps(func)
    def check_core():
        key = get_argument_from_header('APIKEY', '')
        if not key or key != api_key:
            return json_response(CME.UNAUTHORIZED_CALL)
        result = func()
        return result

    return check_core


def get_vagrant_ip():
    """
    获取vagrant ip
    :return:
    """
    return socket.gethostbyname(socket.gethostname())


def get_order_of_item(target, items):
    """
    获取target所在的items顺序
    :return:
    """
    for index, item in enumerate(items):
        if target == item:
            return index + 1

    return -1


def get_request_ip():
    """获取请求的IP,先从header中获取X-Real-Ip,再解析remote_addr"""
    real_user_ip = get_argument_from_header('X-Real-Ip')
    if not real_user_ip:
        return flask.request.remote_addr

    return real_user_ip


def make_celery(app):
    celery = Celery(
        app.import_name,
        backend=app.config['CELERY_RESULT_BACKEND'],
        broker=app.config['CELERY_BROKER_URL']
    )
    celery.conf.update(app.config)

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery


class CascaderGenerator(object):
    @classmethod
    def create(cls, infos):
        tree = []
        for item in infos:
            cls.insert_item_to_tree(tree, item)
        return tree

    @classmethod
    def insert_item_to_tree(cls, tree, item):
        if not item:
            return
        if not tree:
            e = {
                'value': item[0],
                'label': item[0],
                'children': [],
            }
            tree.append(e)
            cls.insert_item_to_tree(e['children'], item[1:])
        else:
            find = False
            for t in tree:
                if t['value'] == item[0]:
                    find = True
                    break
            if find:
                cls.insert_item_to_tree(t['children'], item[1:])
            else:
                e = {
                    'value': item[0],
                    'label': item[0],
                    'children': [],
                }
                tree.append(e)


def parse_imgs_from_html(html):
    soup = BeautifulSoup(html)
    images = []
    for img in soup.findAll('img'):
        images.append(img.get('src'))
    return images


def load_disease_db():
    db_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data/disease/json")
    plant_mapping = {
        "apple": "苹果",
        "caomei": "草莓",
        "cherry": "樱桃",
        "cuke": "黄瓜",
        "dadou": "大豆",
        "ganshu": "甘薯",
        "grape": "葡萄",
        "huasheng": "花生",
        "lajiao": "辣椒",
        "malingshu": "马铃薯",
        "mianhua": "棉花",
        "peach": "桃树",
        "pear": "梨树",
        "wheat": "小麦",
        "yumi": "玉米",
    }
    result = []
    for d in os.listdir(db_dir):
        plant_code = d.split("_")[-1]
        if plant_code not in plant_mapping:
            continue

        plant_name = plant_mapping[plant_code]
        for f in os.listdir(os.path.join(db_dir, d)):
            data = open(os.path.join(db_dir, d, f), 'rb').read().strip()
            disease = json.loads(data)

            result.append({
                "plant_name": plant_name,
                "disease": disease,
            })
    return result


def get_sorted_join_str(json_dict):
    list_str = []
    for key in sorted(json_dict.keys()):
        dict_val = json_dict[key]
        # 递归调用
        if dict_val:
            if isinstance(dict_val, dict):
                list_str.append(key + "=" + get_sorted_join_str(dict_val))
            else:
                if type(dict_val) == int:
                    dict_val = str(dict_val)
                list_str.append(key + "=" + dict_val)
    return "&".join(list_str)
