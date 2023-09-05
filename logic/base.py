# -*-coding: utf-8 -*-
"""model操作层base"""
from initapp import db
import datetime
import sqlalchemy
from common.log import debug_logger


class BaseProxy(object):

    @classmethod
    def get_by_id(cls, _id):
        # print(_id)
        result = db.session.query(cls).filter(cls.id == _id).first()
        # print(result)
        return result

    @classmethod
    def create(cls, **kwargs):
        """
        创建用户
        :param kwargs:
        :return:
        """
        try:
            instance = cls(**kwargs)
            db.session.add(instance)
            db.session.commit()
            return instance
        except sqlalchemy.exc.IntegrityError as e:
            debug_logger.error("BaseProxy.create error: {}".format(str(e)))
            db.session.rollback()
            return

    def update(self, **kwargs):
        """
        修改用户信息
        :param kwargs:
        :return:
        """
        kwargs.update({'updated_at': datetime.datetime.now()})
        try:
            for field in kwargs:
                to_value = kwargs[field]
                if to_value == getattr(self, field):
                    continue
                setattr(self, field, kwargs[field])

            db.session.commit()
            return self
        except sqlalchemy.exc.IntegrityError as e:
            import traceback
            debug_logger.error(traceback.format_exc())
            return
