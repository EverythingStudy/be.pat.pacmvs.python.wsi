# -*-coding: utf-8 -*-
"""
枚举类型定义
"""
from enum import Enum


class EnumBase(Enum):
    """
    定义形式如:
        PARTNER = (1, '机构数据集')
    的枚举类型的基类
    """
    @classmethod
    def from_code(cls, code):
        members = cls.__members__
        try:
            code = int(code)
        except:
            pass

        for _ in members:
            member = members.get(_)
            if member.value[0] == code:
                return member

    @property
    def desc(self):
        return self.value[1]

    @property
    def code(self):
        return self.value[0]

    @classmethod
    def get_all_values(self):
        values = set([])
        members = self.__members__
        for _ in members:
            member = members.get(_)
            values.add(member.value[0])

        return values


class UserStatus(EnumBase):
    """用户状态"""
    ACTIVE = (1, '正常')
    DISABLED = (2, '禁用')


class UserBuiltinRole(EnumBase):
    """内置的用户角色"""
    BUILTIN_SYSTEM_ADMIN = ('BUILTIN_SYSTEM_ADMIN', '内置系统管理员')
    BUILTIN_CORP_ADMIN = ('BUILTIN_CORP_ADMIN', '内置企业管理员')


class CorpStatus(EnumBase):
    """企业状态"""
    ACTIVE = (1, '正常')
    DISABLED = (2, '禁用')


class RoleStatus(EnumBase):
    """角色状态"""
    ACTIVE = (1, '正常')
    DISABLED = (2, '禁用')


class PredefineFieldType(EnumBase):
    """预定义字段的类型"""
    NUMBER = (1, '数值型')
    STRING = (2, '字符串型')


class DeviceTemplateFieldType(EnumBase):
    """
    设备模板字段取值类型
    """
    NUMBER = (1, '数值型')
    STRING = (2, '字符串型')
    IMAGE = (3, '图片')
    PREDEFINE = (4, '预定义数据')
    DATE = (7, '日期')


DeviceTemplateFilterableFieldType = (1, 2, 4)


class FaultTemplateFieldType(EnumBase):
    """
    故障模板字段取值类型
    """
    NUMBER = (1, '数值型')
    STRING = (2, '字符串型')
    IMAGE = (3, '图片')
    PREDEFINE = (4, '预定义数据')
    DEVICE_TEMPLATE = (5, '设备模板')
    CUSTOME_SUB_TABLE = (6, '自定义子表')
    DATE = (7, '日期')


class AggregationType(EnumBase):
    """
    聚合类型
    """
    SUM = (1, '求和')
    COUNT = (2, '计数')
    DISTINCT = (3, '去重聚合')


class ChartType(EnumBase):
    """
    图表类型
    """
    BAR = (1, '柱状图')
    LINE = (2, '折线图')


class NumOpType(EnumBase):
    """
    filter运算类型
    """
    EQUAL = ('equal', '等于')
    NOT_EQUAL = ('notequal', '不等于')
    LT = ('lt', '小于')
    GT = ('gt', '大于')


class StringOpType(EnumBase):
    """
    字符串操作类型
    """
    EQUAL = ('equal', '等于')
    NOT_EQUAL = ('notequal', '不等于')
    CON = ('con', '包含')
    NOTCON = ('notcon', '不包含')
    NULL = ('null', '为空')
    NOTNULL = ('notnull', '不为空')


class AnalyzeType(EnumBase):
    """
    分析类型
    """
    ONE_FACTOR = (1, '单因素占比分析工具')
    TWO_FACTOR = (2, '双因素占比分析工具')
    FAULT_RATE = (3, '故障率-MTBF-故障次序分析工具')
    REPAIR_COST = (4, '维修时间成本分析工具')


class AnalyzeIntervalType(EnumBase):
    """
    分析间隔类型
    """
    MONTH = (1, '月')
    DAY = (2, '日')
    YEAR = (3, '年')


DTFT = DeviceTemplateFieldType
FTFT = FaultTemplateFieldType
AIT = AnalyzeIntervalType
