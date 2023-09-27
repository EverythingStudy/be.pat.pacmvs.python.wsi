"""
Image API
"""
import json

import cv2
import numpy as np
from PIL import Image, ImageChops
from flask import make_response

from common.cache import memory_cache
from common.error import CME
from common.log import debug_logger
from common.util import json_response
from handlers.apicore import image
from handlers.apicore.zoomifyer import Zoomifyer, tile_piexl_to_byte
from initapp import app, redis_cache
from logic.image import ImageProxy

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
    for key in memory_cache.get_list():
        result = result + f'{key},{memory_cache.get_value(key)}<br/>'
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


@app.route('/showTile/<int:image_id>/<tileGroup>/<int:tier>-<int:col>-<int:row>.<format>', methods=["GET"])
def zoomify_slide(image_id, tileGroup, tier, col, row, format):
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
    except:
        return json_response(CME.ERROR_PARAMS_INVALID)

    # 查询图像存储路径
    try:
        # image_path = redis_cache.get("image:" + image_id)
        # if image_path is None:
        #     image = ImageProxy.get_by_image_id(image_id)
        #     image_path = image.image_path
        image_path = get_file_path(image_id)
    except:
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


@app.route('/showTileGam/<int:image_id>/<gam>/<tileGroup>/<int:tier>-<int:col>-<int:row>.<format>', methods=["GET"])
def zoomify_slide_gam(image_id, gam, tileGroup, tier, col, row, format):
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
        # debug_logger.info(f"0:{image_id}-{tier}-{col}-{row}")
    except:
        return json_response(CME.ERROR_PARAMS_INVALID)

    try:
        # 查询图像存储路径
        image_path = get_file_path(image_id)
        if image_path is not None:
            # 利用Zoomifyer读取WSI图片

            debug_logger.info(f"0:{image_path}")
            zoom = Zoomifyer(image_path)

            # 获取tile_pixel
            resp_pixel = zoom.get_tile(tier, col, row)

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
        else:
            return "no file"
    except:
        return "Zoomifyer process error"


@app.route('/showTileGamInv/<int:image_id>/<gam>/<tileGroup>/<int:tier>-<int:col>-<int:row>.<format>', methods=["GET"])
def zoomify_slide_gam_inv(image_id, gam, tileGroup, tier, col, row, format):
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
        # debug_logger.info(f"0:{image_id}-{tier}-{col}-{row}")
    except:
        return json_response(CME.ERROR_PARAMS_INVALID)

    # 查询图像存储路径
    try:
        image_path = get_file_path(image_id)
    except:
        return "no file"

    # 利用Zoomifyer读取WSI图片
    try:
        debug_logger.info(f"0:{image_path}")
        zoom = Zoomifyer(image_path)

        # 获取tile_pixel
        resp_pixel = zoom.get_tile(tier, col, row)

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
# FILE_MEMORY_CACHE.set_value(100, 'd://home/uploadPath/big/20220804/20220804141813763.svs')  # 设置一个 3 秒过期的键值对
# return  FILE_MEMORY_CACHE.get_value(100)



def get_file_path(image_id):
    # 2.从redis缓存中查询
    image_path = redis_cache.get("path_image:" + str(image_id))
    debug_logger.info(f"image_id:{image_id}")
    debug_logger.info(f"从Redis中读取文件路径image_path:{image_path}")
    if image_path is not None:
        return image_path
    else:
        # 3.从Mysql数据库中查询
        image = ImageProxy.get_by_image_id(image_id)
        if image is not None:
            image_path = image.image_path
            if image_path is not None:
                debug_logger.info(f"image_path:{image_path}")
                # 更新redis缓存
                redis_cache.set("path_image:" + str(image_id), image_path)
                return image_path
    return "noFile"
"""

'''

def get_file_path(image_id):
    # 1.从Python缓存中查询
    image_path = FILE_MEMORY_CACHE.get_value(image_id)
    if image_path:
        return image_path
    else:
        # 2.从redis缓存中查询
        image_path = redis_cache.get("path_image:" + str(image_id))
        if image_path:
            # 更新Python缓存
            FILE_MEMORY_CACHE.set_value(image_id, image_path)
            return image_path
        else:
            debug_logger.info(f"image_id:{image_id}")
            # 3.从Mysql数据库中查询
            print("image_id : " + str(image_id))
            image = ImageProxy.get_by_image_id(image_id)
            debug_logger.info(f"image:{image}")

            if image:
                image_path = image.image_path
                if image_path:
                    debug_logger.info(f"image_path:{image_path}")
                    # 更新Python缓存
                    FILE_MEMORY_CACHE.set_value(image_id, image_path)
                    # 更新redis缓存
                    redis_cache.set("image:" + image_id, image_path)
                    return image_path
    return "noFile"
'''


def get_file_path(image_id):
    # 1.从Python缓存中查询
    image_path = memory_cache.get_value(image_id)
    if image_path is not None:
        return image_path
    else:
        # 2.从redis缓存中查询
        image_path = redis_cache.get("path_image:" + str(image_id))
        if image_path is not None:
            # 更新Python缓存
            memory_cache.set_value(image_id, image_path, 60)
            return image_path
        else:
            # 3.从Mysql数据库中查询
            image_obj = ImageProxy.get_by_image_id(image_id)
            if image_obj is not None:
                image_path = image_obj.image_path
                if image_path is not None:
                    # 更新Python缓存
                    memory_cache.set_value(image_id, image_path, 60)
                    # 更新redis缓存
                    redis_cache.set("image:" + image_id, image_path)
                    redis_cache.expire("image:" + image_id, 60)
                    return image_path
    return None
