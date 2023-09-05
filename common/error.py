# -*-coding: utf-8 -*-
"""
错误码定义
"""
from .define import EnumBase


class CodeMsgEnum(EnumBase):
    SIGNATURE_ERROR = (-3, "签名错误")
    UNAUTHORIZED_CALL = (-2, '未授权的调用')
    SYS_ERR = (-1, 'System Error')
    OK = (0, 'OK')
    ERROR_PARAMS_INVALID = (10000, '参数错误')

    # User
    ERROR_USER_NEED_LOGIN = (10001, "需要登录")
    ERROR_USER_PHONE_DUPLICATE = (10002, "手机号重复")
    ERROR_USER_CREATE_ERROR = (10003, "用户创建失败")
    ERROR_USER_VERIFY_CODE_MISMATCH = (10004, "验证码手机号不匹配")
    ERROR_USER_LOGIN_FAIL = (10005, "登录失败，请检查账号密码")
    ERROR_ACCOUNT_SMS_TOO_FREQUENCY = (10006, "验证码获取太频繁，稍后重试")
    ERROR_ACCOUNT_SMS_SEND_ERROR = (10007, "验证码获取失败")
    ERROR_PASSWORD_ERROR = (10008, "密码错误")
    ERROR_PHONE_ERROR = (10009, "手机号错误")
    ERROR_PHONE_NOT_EXIST = (10010, "该手机号尚未注册")
    ERROR_USER_DISABLED = (10011, "该账号已被平台禁用")

    # order
    ERROR_ORDER_PRICE_CHANGED = (10100, "订单金额已改变，请刷新后下单")
    ERROR_ORDER_INVALID = (10101, "无效订单")
    ERROR_ORDER_CREATED_FAILED = (10102, "下单失败")

    # recognition
    ERROR_RECOGNITION_FREE_NO_SUBSCRIPTION = (10200, "免费版用户尚未订阅农作物")

    # subscription
    ERROR_SUBSCRIPTION_ALREADY_SUBSCRIBED = (10300, "已经订阅")
    ERROR_SUBSCRIPTION_NOT_SUBSCRIBED = (10301, "尚未订阅")
    ERROR_SUBSCRIPTION_EXCEED_LIMIT = (10302, "订阅超出了限制")

    # expert service
    ERROR_EXPERT_SERVICE_NOT_ENOUGH = (10400, "专家服务次数不足")

    # admin
    ERROR_ADMIN_VERIFY_FAILED = (20001, "用户名密码不匹配")
    ERROR_APP_VERSION = (20002, "版本号必须比最新的大")
    ERROR_ROLE_CREATE = (20003, "角色创建错误")
    ERROR_ROLE_UPDATE = (20004, "角色更新错误")
    ROLE_BUILTIN_CANNOT_UPDATE = (20005, "内置角色禁止编辑")
    ROLE_BUILTIN_CANNOT_DELETE = (20006, "内置角色禁止删除")
    ROLE_IN_USE = (20007, "此角色使用中")
    ACCOUNT_IN_USE = (20008, "禁止删除,此账户有关联的渠道")
    ACCOUNT_EXIST = (20009, "username已存在")
    ERROR_CHANNEL_CHECK_FAILED = (20010, "channel越权")

    # partner
    ERROR_PARTNER_SING_ERROR = (80001, "sign错误")
    ERROR_PARTNER_APP_ERROR = (80002, "APP解析错误")
    ERROR_PARTNER_USER_ERROR = (80003, "用户解析错误")

    # partner
    ERROR_DUCG_RESP_ERROR = (80100, "获取Token失败")
    ERROR_DUCG_DN_NO = (80101, "就诊号不存在")

    # wechat partner
    ERROR_WECHAT_LOGIN_ERROR = (80200, "获取微信OpenID失败")


CME = CodeMsgEnum
