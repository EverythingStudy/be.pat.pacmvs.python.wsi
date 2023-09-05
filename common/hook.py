# -*-coding: utf-8 -*-
"""
flask request hook
"""
import time
import uuid
import json
import traceback
import flask
from .log import debug_logger
from common.util import json_response, get_argument_from_header, get_request_ip
from common.error import CME
from common.email import send_mail_util_ttls

IGNORE_URLS = ['heartbeat', 'png', 'jpg']


def hook_init(app):
    @app.before_request
    def before_request():
        for ignore_url in IGNORE_URLS:
            if flask.request.url.find(ignore_url) >= 0:
                return

        flask.request.start = int(time.time() * 1000)
        request_id = get_argument_from_header('RequestId', str(uuid.uuid4()))
        flask.request.request_id = request_id
        try:
            request_json = flask.request.json
        except:
            request_json = None

        url = flask.request.url
        method = flask.request.method
        args = flask.request.args
        form = flask.request.form

        debug_logger.debug(f"[Request] RequestId: {request_id} URL: {url} IP:{get_request_ip()} Method: {method} Request.headers: {flask.request.headers}")
        debug_logger.debug(f"[Request] RequestId: {request_id} Request.json: {request_json} " \
                           f"Request.args: {args} Request.form: {form} ")

    # @app.before_request
    # def check_partner_app():
    #     from common.user import PartnerUserUtil
    #     if flask.request.url.find("/partnerapi/") >= 0 and not PartnerUserUtil.parse_app():
    #         return json_response(CME.ERROR_PARTNER_APP_ERROR)

    @app.errorhandler(500)
    def error_handler(error):
        """拦截请求"""
        request_id = flask.request.request_id
        debug_logger.error("[Request Error] RequestId:{} traceback: {}".format(request_id, traceback.format_exc()))
        response = json_response(CME.SYS_ERR)
        response.headers['RequestId'] = request_id
        try:
            msg = "[Request Error] RequestId:{} traceback: {}".format(request_id, traceback.format_exc())
            send_mail_util_ttls(['10000@qq.com'], subject='FMIS Alert', html_msg=msg)
        except:
            pass
        return response

    # @app.after_request
    # def after_request(response):
    #     """
    #     Bug:
    #         https://github.com/closeio/Flask-gzip/issues/7
    #         https://github.com/pallets/flask/issues/1895
    #     Fix:
    #         response为文件流类型的response,direct_passthrough应当为False才能走after_request
    #     """
    #     for ignore_url in IGNORE_URLS:
    #         if flask.request.url.find(ignore_url) >= 0:
    #             return response
    #
    #     request_id = flask.request.request_id
    #     start = flask.request.start
    #     cost = int(time.time() * 1000) - start
    #
    #     response.headers['RequestId'] = request_id
    #     response.headers['cache-control'] = 'no-cache'
    #     response.direct_passthrough = False
    #     try:
    #         log_response = json.loads(response.data)
    #     except:
    #         log_response = str(response.data)
    #     # headers = response.headers.getlist()
    #     headers = []
    #     status = response.status
    #
    #     if response.content_type.find('image/jpg') < 0 \
    #             and response.content_length is not None \
    #             and response.content_length < 1000 * 100:
    #         debug_logger.debug(f"[Response] RequestId: {request_id} Headers: {headers} " \
    #                            f"Status:{status} Response: {log_response} Cost: {cost} ")
    #     else:
    #         debug_logger.debug(f"[Response] RequestId: {request_id} Cost: {cost} Body Too Large and Ignore")
    #
    #     return response
