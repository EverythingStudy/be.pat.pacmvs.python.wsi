"""
Image API
"""
import json
import cv2
from PIL import Image, ImageChops
import traceback,time
from common.error import CME
from common.file_cache import FILE_MEMORY_CACHE
from common.log import debug_logger
from common.util import get_argument, json_response
from initapp import app, redis_cache
from handlers.apicore import image
from handlers.apicore.zoomifyer import Zoomifyer, ZoomifyGenerator, tile_piexl_to_byte, has_ICCProfile
from handlers.apicore.slide_obj_cache import SlideCache

from logic.image import ImageProxy, SubImageProxy
from flask import make_response

import numpy as np

from flask_cachecontrol import cache

import socket
import os


@app.route('/check')
def check():
    return "123"


@app.route('/ip')
def hello_guys():
    ip = socket.gethostbyname(socket.gethostname())
    return ip


@app.route('/envip')
def getip():
    ip = os.getenv("localip")
    return ip


# @app.route('/api/v1/image/getPathList', methods=["GET"])
# def image_get_path_list():
#     images = ImageProxy.get_list_rows()
#     dump(images)

"""
获取图像列表 
http://127.0.0.1:5000/api/v1/image/getList
"""


@app.route('/api/v1/image/getList', methods=["GET"])
def image_get_list():
    return image.get_list()


"""
获取缓存中的图像列表
http://127.0.0.1:5000/cache_list
"""


@app.route('/cache_list', methods=["GET"])
def file_memory_cache_list():
    result = ""
    for key in FILE_MEMORY_CACHE.get_list():
        result = result + f'{key},{FILE_MEMORY_CACHE.get_value(key)}<br/>'
        # print(key,FILE_MEMORY_CACHE.get_value(key))
    return json.dumps(result)


"""
获取单个图像详细信息
http://127.0.0.1:5000/api/v1/image/78/get_detail
"""


@app.route('/api/v1/image/<image_id>/getDetail', methods=["GET"])
def image_detail(image_id):
    return image.get_detail(image_id)


@app.route('/api/v1/image/<image_id>/getDetailData', methods=["GET"])
def get_detail_data(image_id):
    return image.get_detail_data(image_id)

"""
查询图像存储路径
http://127.0.0.1:5000/api/v1/image/78/get_detail
"""


@app.route('/api/v1/image/<image_id>/getZoomifyImage', methods=["GET"])
def zoomify_image(request, image_id, group, tier, col, row, format):
    # 查询图像存储路径
    image = ImageProxy.get_by_image_id(image_id)
    image_path = image.image_path

    # 利用Zoomifyer读取WSI图片
    zoom = Zoomifyer(image_path)
    # 获取tile_pixel
    resp_pixel = zoom.get_tile(tier, col, row)

    # cv2.imread( np.asarray(resp_pixel))

    if format == 'jpg':
        format = 'jpeg'
    resp_byte = tile_piexl_to_byte(resp_pixel, format)

    resp = make_response(resp_byte)
    resp.headers['content-type'] = 'image/' + format
    resp.headers['Image-Height'] = zoom.tile.height
    resp.headers['Image-Width'] = zoom.tile.width
    resp.headers['Connection'] = 'keep-alive'

    return resp


"""
利用Zoomifyer读取WSI图片
http://127.0.0.1:5000/api/v1/image/getZoomifySlide

http://127.0.0.1:5000/api/v1/image/getZoomifySlide?tier=8&col=0&row=0&format=jpg


http://127.0.0.1:5000/api/v1/image/getZoomifySlide/<tier>-<col>-<row>.jpg

#def zoomify_slide(tier, col, row, format):


http://127.0.0.1:5000/api/v1/image/getZoomifySlide/3/0-0-0.jpg
http://172.31.2.65:5000/api/v1/image/getZoomifySlide/3/0-0-0.jpg

#@app.route('/api/v1/image/getZoomifySlide/<int:image_id>/<TileGroup>/<int:tier>-<int:col>-<int:row>.<format>', methods=["GET"])


http://172.31.2.65:5000/showTile/3/TileGroup0/0-0-0.jpg
 
"""


@app.route('/showTile/<int:image_table>/<int:image_id>/<tileGroup>/<int:tier>-<int:col>-<int:row>.<format>', methods=["GET"])
@cache(max_age=3600, public=True)
def zoomify_slide(image_id, image_table, tileGroup, tier, col, row, format):
    try:
        # tier = int(get_argument("tier").strip())
        # col = int(get_argument("col").strip())
        # row =  int (get_argument("row").strip())
        # format = get_argument("format")
        tier = int(tier)
        col = int(col)
        row = int(row)
        format = format.lower()
        image_id = int(image_id)
    except Exception as e:
        print('error=====', str(e))
        return json_response(CME.ERROR_PARAMS_INVALID)

    # 查询图像存储路径
    try:
        # image_path = redis_cache.get("image:" + image_id)
        # if image_path is None:
        #     image = ImageProxy.get_by_image_id(image_id)
        #     image_path = image.image_path
        if image_table == 1:
            image_table = 'tb_image'
        elif image_table == 2:
            image_table = 'tb_sub_image'
        image_path = get_file_path(image_id, image_table)
    except Exception as e:
        print('error=====', str(e))
        return "no file"

    # 利用Zoomifyer读取WSI图片
    try:
        zoom = Zoomifyer(image_path)

        # 获取tile_pixel
        resp_pixel = zoom.get_tile(tier, col, row)

        if format == 'jpg':
            format = 'jpeg'
        resp_byte = tile_piexl_to_byte(resp_pixel, format)
        resp = make_response(resp_byte)
        resp.headers['content-type'] = 'image/' + format
        resp.headers['Image-Height'] = zoom.tile.height
        resp.headers['Image-Width'] = zoom.tile.width
        # resp.headers['Connection'] = 'keep-alive'

        # time.sleep(2)
        # resp_pixel.close()
        del resp_pixel
        del zoom
        del resp_byte
        return resp
    except:
        return "Zoomifyer process error"

# 全局缓存字典
zoomifyer_cache = {}
slide_cache = SlideCache()

@app.route('/showTileGam/<int:image_table>/<int:image_id>/<gam>/<color_enhance>/<tileGroup>/<int:tier>-<int:col>-<int:row>.<format>', methods=["GET"])
@cache(max_age=3600, public=True)
def zoomify_slide_gam(image_id, gam, image_table, color_enhance, tileGroup, tier, col, row, format):
    try:
        tier = int(tier)
        col = int(col)
        row = int(row)
        gamma = float(gam)
        format = format.lower()
        image_id = int(image_id)
        color_enhance = int(color_enhance)
    except:
        return json_response(CME.ERROR_PARAMS_INVALID)

    # 查询图像存储路径
    try:
        if image_table == 1:
            image_table = 'tb_image'
        elif image_table == 2:
            image_table = 'tb_sub_image'
        image_path = get_file_path(image_id, image_table)

    except Exception as e:
        err_msg = "\n{}".format(traceback.format_exc())
        debug_logger.error(f"{err_msg}")
        return "no file"
    
    # 利用Zoomifyer读取WSI图片
    try:
        temp_image_name = os.path.split(image_path)[1]
        image_format = os.path.splitext(temp_image_name)[1]  # 获取图像文件后缀  
        debug_logger.info(f"---image_format-----{image_format}-------image_format------")
        if image_format == ".svs":
            debug_logger.info(f"0:{image_path}")
            start_time = time.time()
            zoom = slide_cache.get(image_path)
            debug_logger.info(f"{type(zoom)}")
            if zoom is None:
                slide_cache.put(image_path)
                zoom = slide_cache.get(image_path)
                debug_logger.info(f"-缓存数量-:{slide_cache.size()}------")
            debug_logger.info(f"--------{time.time()-start_time}-------------")
        else:
            zoom = Zoomifyer(image_path)
            
        # 获取tile_pixel
        resp_pixel = zoom.get_tile(tier, col, row, color_enhance)
        if format == 'jpg':
            format = 'jpeg'

        # 如果gamma值为1不处理
        if gamma == float(1):
            resp_byte = tile_piexl_to_byte(resp_pixel, format)
        else:
            img = gamma_transform(np.asarray(resp_pixel), gamma)
            corrected_img = Image.fromarray(img)
            resp_byte = tile_piexl_to_byte(corrected_img, format)
            del img
            del corrected_img

        resp = make_response(resp_byte)
        resp.headers['content-type'] = 'image/' + format
        resp.headers['Image-Height'] = zoom.tile.height
        resp.headers['Image-Width'] = zoom.tile.width

        del resp_pixel
        del zoom
        del resp_byte
        return resp
    except:
        return "Zoomifyer process error"

# tb_sub_image 2 , tb_image  1
@app.route('/showTileGamInv/<int:image_table>/<int:image_id>/<gam>/<color_enhance>/<tileGroup>/<int:tier>-<int:col>-<int:row>.<format>', methods=["GET"])
@cache(max_age=3600, public=True)
def zoomify_slide_gam_inv(image_id, gam,image_table, color_enhance, tileGroup, tier, col, row, format):
    try:
        # tier = int(get_argument("tier").strip())
        # col = int(get_argument("col").strip())
        # row =  int (get_argument("row").strip())
        # format = get_argument("format")
        tier = int(tier)
        col = int(col)
        row = int(row)
        gamma = float(gam)
        format = format.lower()
        image_id = int(image_id)
        color_enhance = int(color_enhance)
        # debug_logger.info(f"0:{image_id}-{tier}-{col}-{row}")
    except:
        return json_response(CME.ERROR_PARAMS_INVALID)

    # 查询图像存储路径
    try:
        if image_table == 1:
            image_table = 'tb_image'
        elif image_table == 2:
            image_table = 'tb_sub_image'
        image_path = get_file_path(image_id, image_table)

    except:
        return "no file"

    # 利用Zoomifyer读取WSI图片
    try:
        debug_logger.info(f"0:{image_path}")
        zoom = Zoomifyer(image_path)

        # 获取tile_pixel
        resp_pixel = zoom.get_tile(tier, col, row, color_enhance)

        if format == 'jpg':
            format = 'jpeg'

        # 如果gamma值为1不处理
        if gamma == float(1):
            # 图像反转
            resp_pixel_inverse = ImageChops.invert(resp_pixel)
            resp_byte = tile_piexl_to_byte(resp_pixel_inverse, format)
        else:
            img = gamma_transform(np.asarray(resp_pixel), gamma)
            corrected_img = Image.fromarray(img)
            # 图像反转
            resp_pixel_inverse = ImageChops.invert(corrected_img)
            resp_byte = tile_piexl_to_byte(resp_pixel_inverse, format)
            del img
            del corrected_img

        resp = make_response(resp_byte)
        resp.headers['content-type'] = 'image/' + format
        resp.headers['Image-Height'] = zoom.tile.height
        resp.headers['Image-Width'] = zoom.tile.width

        del resp_pixel
        del zoom
        del resp_byte
        return resp
    except:
        return "Zoomifyer process error"


"""
获取tile_pixel
http://127.0.0.1:5000/api/v1/image/78/get_detail
"""


def zoomify_slide_svs(request, slug, group, tier, col, row, format):
    # 利用Zoomifyer读取WSI图片
    zoom = Zoomifyer('/worker/tests/testZoomify/zoomifyImages/400M.svs')
    # zoom = Zoomifyer('/worker/tests/testZoomify/zoomifyImages/AI202105_R17-xx-RD_19-00135-3_4M.svs')

    # 获取tile_pixel
    resp_pixel = zoom.get_tile(tier, col, row)

    # 获取tile_byte
    if format == 'jpg':
        format = 'jpeg'
    resp_byte = tile_piexl_to_byte(resp_pixel, format)
    resp = make_response(resp_byte)
    resp.headers['content-type'] = 'image/' + format
    resp.headers['Image-Height'] = zoom.tile.height
    resp.headers['Image-Width'] = zoom.tile.width
    return resp


"""
gamma变换
"""


def gamma_transform(img, gamma):
    gamma_table = [np.power(x / 255.0, gamma) * 255.0 for x in range(256)]
    gamma_table = np.round(np.array(gamma_table)).astype(np.uint8)
    return cv2.LUT(img, gamma_table)


"""
查询图像存储路径
"""


def get_file_path(image_id, image_table):
    # FILE_MEMORY_CACHE.set_value(100, 'd://home/uploadPath/big/20220804/20220804141813763.svs')  # 设置一个 3 秒过期的键值对
    # return  FILE_MEMORY_CACHE.get_value(100)
    image_key = image_table + "__" +str(image_id)
    try:
        # 1.从Python缓存中查询
        image_key = image_table + "__" +str(image_id)
        image_path = FILE_MEMORY_CACHE.get_value(image_key)
        return image_path
    except:
        # 2.从redis缓存中查询
        image_path = redis_cache.get("path_image:" + str(image_key))
        if image_path:
            # 更新Python缓存
            FILE_MEMORY_CACHE.set_value(image_key, image_path)
            return image_path
        else:
            debug_logger.info(f"image_id:{image_id}")
            # 3.从Mysql数据库中查询
            print("image_id : " + str(image_id))
            if image_table == 'tb_image':
                image = ImageProxy.get_by_image_id(image_id)
            elif image_table == 'tb_sub_image':
                image = SubImageProxy.get_by_image_id(image_id)
            debug_logger.info(f"image:{image}")

            if image:
                image_path = image.image_path
                debug_logger.info(f"image_path:{image_path}")
                # 更新Python缓存
                FILE_MEMORY_CACHE.set_value(image_key, image_path)
                # 更新redis缓存
                redis_cache.set("image:" + image_key, image_path)
                return image_path
    return "noFile"

import flask
@app.route('/get_has_iccprofile/<int:image_table>/<int:image_id>/', methods=["GET"])
def get_has_iccprofile(image_id, image_table):

    try:
        image_id = int(image_id)
        # color_enhance = int(color_enhance)
    except:
        return json_response(CME.ERROR_PARAMS_INVALID)

    # 查询图像存储路径
    try:
        if image_table == 1:
            image_table = 'tb_image'
        elif image_table == 2:
            image_table = 'tb_sub_image'
        image_path = get_file_path(image_id, image_table)

    except:
        return flask.jsonify(code=500, message='No File')
    
    if image_path == 'noFile':
        return flask.jsonify(code=500, message='No File')

    # 利用Zoomifyer读取WSI图片
    try:
        debug_logger.info(f"0:{image_path}")

        # 判断图片是否具有ICCProfile
        flag = has_ICCProfile(image_path)
        if flag:
            return flask.jsonify(code=200, message='success', data=True)
        else:
            return flask.jsonify(code=200, message='', data=False)
    except:
        return flask.jsonify(code=200, message='', data=False)
