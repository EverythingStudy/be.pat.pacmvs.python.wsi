# -*-coding: utf-8 -*-
"""
image logic operation
"""
from common.util import dt_to_str, parse_imgs_from_html
from initapp import db, app
from .base import BaseProxy
from models.image import Image, SubImage
from sqlalchemy.orm import load_only

class ImageProxy(BaseProxy, Image):

    def cvt_info(self):
        data = {
            "imageId": self.image_id,  # 图像id
            "imageName": self.image_name,  # 图像名称（文件名）
            "imagePath": self.image_path,  # 图片的绝对路径
            "imageUrl": self.image_url,  # 图像url地址  elf.parse_image_urls()   app.config['BLOG_DETAIL_URL'].format(id=self.id),
            "thumbUrl": self.thumb_url,  # 缩略图url地址
            "macroUrl": self.macro_url,  # macro图片URL地址
            "labelUrl":self.label_url,  # label图片URL地址
            "format": self.format,  # 文件格式
            "width": self.width,  # 宽度
            "height": self.height,  # 高度
            "depth": self.depth,  # 深度
            "size": self.size,  # 大小
            "globalSize": self.global_size,  # 全局大小
            "resolvingPower": self.resolving_power,  # 分辨率
            "tileCountList": self.tile_count_list,  # 每层的切片个数
            "levelCount": self.level_count,  # 总层数
            "chunkTotal": self.chunk_total,  # 前端总切片个数
            "md5": self.md5,  # 图片的Md5值
            "resolutionX": self.resolution_x,  # x轴分辨率
            "resolutionY": self.resolution_y,  # y轴分辨率
            "sourceLens": self.source_lens,  # 原放大倍数
            "processFlag": self.process_flag,  # 图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)
            "createBy": self.create_by,  # 创建人ID
            "createTime":  dt_to_str(self.create_time),  # 创建时间
            "updateBy": self.update_by,  # 更新人ID
            "updateTime": dt_to_str(self.update_time),  # 最后修改时间
        }
        return data


    """
    查询图像列表
    """
    @classmethod
    def get_list(cls, options, start_index, end_index):
        query = db.session.query(cls).filter(cls.process_flag == 1) #1上传成功并合并的图像

        if options.get("image_id"):
            query = query.filter(cls.image_id == options.get("image_id"))

        # if options.get("image_name"):
        #    query = query.filter(cls.image_name.like(f"%%{options.get('image_name')}%%"))

        images = query.order_by(cls.image_id.desc()).slice(start_index, end_index).all()
        total = query.count()
        return total, [_.cvt_info() for _ in images]

    """
    查询图像列表,特定列
    """
    @classmethod
    def get_list_rows(cls):
        query = db.session.query(cls).filter(cls.process_flag == 1)  # 1上传成功并合并的图像
        query = query.filter(cls.image_path.isnot(None)) #文件路径不为空
        query = query.with_entities(Image.image_id,Image.image_path)
        images = query.order_by(cls.image_id.desc()).slice(0, 1000).all()

        #Person.query.with_entities(Person.name).all()

        return images

    """
    查询单一图像详情
    """
    @classmethod
    def get_by_image_id(cls, image_id):
        result = db.session.query(cls).filter(cls.image_id == image_id).first()
        return result



    @classmethod
    def update_archive(cls, image_id):
        image = cls.get_by_id(image_id)
        archived = None
        if image.archived:
            archived = 0
        else:
            archived = 1

        db.session.query(cls).filter(cls.image_id == image_id).update({
            cls.archived: archived,
        })
        db.session.commit()

    @classmethod
    def update_view(cls, image_id, change):
        db.session.query(cls).filter(cls.image_id == image_id).update({
            cls.views: cls.views + change,
        })
        db.session.commit()

    @classmethod
    def delete(cls, image_id):
        db.session.query(cls).filter(cls.image_id == image_id).delete()
        db.session.commit()


class SubImageProxy(BaseProxy, SubImage):
    
    def cvt_info(self):
        data = {
            "imageId": self.image_id,  # 图像id
            "imageName": self.image_name,  # 图像名称（文件名）
            "imagePath": self.image_path,  # 图片的绝对路径
            "imageUrl": self.image_url,  # 图像url地址  elf.parse_image_urls()   app.config['BLOG_DETAIL_URL'].format(id=self.id),
            "thumbUrl": self.thumb_url,  # 缩略图url地址
            "macroUrl": self.macro_url,  # macro图片URL地址
            "labelUrl":self.label_url,  # label图片URL地址
            "format": self.format,  # 文件格式
            "width": self.width,  # 宽度
            "height": self.height,  # 高度
            "depth": self.depth,  # 深度
            "size": self.size,  # 大小
            "globalSize": self.global_size,  # 全局大小
            "resolvingPower": self.resolving_power,  # 分辨率
            "tileCountList": self.tile_count_list,  # 每层的切片个数
            "levelCount": self.level_count,  # 总层数
            "chunkTotal": self.chunk_total,  # 前端总切片个数
            "md5": self.md5,  # 图片的Md5值
            "resolutionX": self.resolution_x,  # x轴分辨率
            "resolutionY": self.resolution_y,  # y轴分辨率
            "sourceLens": self.source_lens,  # 原放大倍数
            "processFlag": self.process_flag,  # 图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)
            "createBy": self.create_by,  # 创建人ID
            "createTime":  dt_to_str(self.create_time),  # 创建时间
            "updateBy": self.update_by,  # 更新人ID
            "updateTime": dt_to_str(self.update_time),  # 最后修改时间
            "viscera_type": self.viscera_type,  #脏器类型
            "is_delete": self.is_delete,    # 是否删除
            "remark": self.remark,      # 备注
            "image_code": self.image_code,    # 图片编号
            "parent_image_code": self.parent_image_code,  #原始图片编码
            "parent_image_name": self.parent_image_name,   #原始图片名称
            "special_id": self.special_id,  # 专题ID
            "slice_batch_number": self.slice_batch_number,  #切片批次号 默认为第一批次
            "audit_status": self.audit_status,   # 审核状态 0：待审核 1：审核通过 2：审核不通过
        }
        return data


    """
    查询图像列表
    """
    @classmethod
    def get_list(cls, options, start_index, end_index):
        query = db.session.query(cls).filter(cls.process_flag == 1) #1上传成功并合并的图像

        if options.get("image_id"):
            query = query.filter(cls.image_id == options.get("image_id"))

        # if options.get("image_name"):
        #    query = query.filter(cls.image_name.like(f"%%{options.get('image_name')}%%"))

        images = query.order_by(cls.image_id.desc()).slice(start_index, end_index).all()
        total = query.count()
        return total, [_.cvt_info() for _ in images]

    """
    查询图像列表,特定列
    """
    @classmethod
    def get_list_rows(cls):
        query = db.session.query(cls).filter(cls.process_flag == 1)  # 1上传成功并合并的图像
        query = query.filter(cls.image_path.isnot(None)) #文件路径不为空
        query = query.with_entities(Image.image_id,Image.image_path)
        images = query.order_by(cls.image_id.desc()).slice(0, 1000).all()

        #Person.query.with_entities(Person.name).all()

        return images

    """
    查询单一图像详情
    """
    @classmethod
    def get_by_image_id(cls, image_id):
        result = db.session.query(cls).filter(cls.image_id == image_id).first()
        return result



    @classmethod
    def update_archive(cls, image_id):
        image = cls.get_by_id(image_id)
        archived = None
        if image.archived:
            archived = 0
        else:
            archived = 1

        db.session.query(cls).filter(cls.image_id == image_id).update({
            cls.archived: archived,
        })
        db.session.commit()

    @classmethod
    def update_view(cls, image_id, change):
        db.session.query(cls).filter(cls.image_id == image_id).update({
            cls.views: cls.views + change,
        })
        db.session.commit()

    @classmethod
    def delete(cls, image_id):
        db.session.query(cls).filter(cls.image_id == image_id).delete()
        db.session.commit()
