# -*-coding: utf-8 -*-
"""
图像表
"""
import datetime
from initapp import db


class Image(db.Model):
    """
    图像表

    CREATE TABLE `tb_image` (
      `image_id` bigint(11) NOT NULL AUTO_INCREMENT COMMENT '图像id',
      `image_name` varchar(200) DEFAULT NULL COMMENT '图像名称（文件名）',
      `image_path` varchar(255) DEFAULT '' COMMENT '图片的绝对路径',
      `image_url` varchar(200) DEFAULT NULL COMMENT '图像url地址',
      `thumb_url` varchar(255) DEFAULT NULL COMMENT '缩略图url地址',
      `macro_url` varchar(255) DEFAULT NULL COMMENT 'macro图片URL地址',
      `label_url` varchar(255) DEFAULT NULL COMMENT 'label图片URL地址',
      `format` varchar(200) DEFAULT NULL COMMENT '文件格式',
      `width` varchar(200) DEFAULT NULL COMMENT '宽度',
      `height` varchar(200) DEFAULT NULL COMMENT '高度',
      `depth` varchar(200) DEFAULT NULL COMMENT '深度',
      `size` varchar(200) DEFAULT NULL COMMENT '大小',
      `global_size` varchar(200) DEFAULT NULL COMMENT '全局大小',
      `resolving_power` varchar(200) DEFAULT NULL COMMENT '分辨率',
      `tile_count_list` varchar(255) DEFAULT NULL COMMENT '每层的切片个数',
      `level_count` int(11) DEFAULT NULL COMMENT '总层数',
      `chunk_total` int(11) DEFAULT NULL COMMENT '前端总切片个数',
      `md5` varchar(255) DEFAULT NULL COMMENT '图片的Md5值',
      `resolution_x` varchar(255) DEFAULT NULL COMMENT 'x轴分辨率',
      `resolution_y` varchar(255) DEFAULT NULL COMMENT 'y轴分辨率',
      `source_lens` int(255) DEFAULT NULL COMMENT '原放大倍数',
      `process_flag` smallint(6) DEFAULT NULL COMMENT '图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)',
      `create_by` bigint(200) DEFAULT NULL COMMENT '创建人ID',
      `create_time` datetime DEFAULT NULL COMMENT '创建时间',
      `update_by` bigint(255) DEFAULT NULL COMMENT '更新人ID',
      `update_time` datetime DEFAULT NULL COMMENT '更新时间',
      PRIMARY KEY (`image_id`)
    ) ENGINE=InnoDB AUTO_INCREMENT=79 DEFAULT CHARSET=utf8mb4 COMMENT='图像表';

        imageId =  image_id # 图像id
        imageName =  image_name          # 图像名称（文件名）
        imagePath =   image_path              # 图片的绝对路径
        imageUrl =   image_url # 图像url地址
        thumbUrl =  thumb_url # 缩略图url地址
        macroUrl = macro_url  # macro图片URL地址
        labelUrl =  label_url # label图片URL地址
        format = format # 文件格式
        width = width  # 宽度
        height = height  # 高度
        depth =  depth # 深度
        size = size  # 大小
        globalSize = global_size  # 全局大小
        resolvingPower =  resolving_power # 分辨率
        tileCountList =  tile_count_list # 每层的切片个数
        levelCount = level_count # 总层数
        chunkTotal = chunk_total # 前端总切片个数
        md5 = md5  # 图片的Md5值
        resolutionX = resolution_x  # x轴分辨率
        resolutionY = resolution_y  # y轴分辨率
        sourceLens = source_lens # 原放大倍数
        processFlag = process_flag # 图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)
        createBy = create_by # 创建人ID
        createTime =  create_time # 创建时间
        updateBy = update_by  # 更新人ID
        updateTime = update_time  # 最后修改时间


    """
    __tablename__ = 'tb_image'

    image_id = db.Column(db.Integer, primary_key=True)  # 图像id
    image_name = db.Column(db.String(255))  # 图像名称（文件名）
    image_path = db.Column(db.String(255))  # 图片的绝对路径
    image_url = db.Column(db.String(255))  # 图像url地址
    thumb_url = db.Column(db.String(255))  # 缩略图url地址
    macro_url = db.Column(db.String(255))  # macro图片URL地址
    label_url = db.Column(db.String(255))  # label图片URL地址
    cache_url = db.Column(db.String(255))  # 1024缩略图路径（用于缓存、标注缩略图时需要）
    multiple = db.Column(db.String(255))  # 原图缩到cache图的倍数
    format = db.Column(db.String(100))  # 文件格式
    width = db.Column(db.String(200))  # 宽度
    height = db.Column(db.String(200))  # 高度
    depth = db.Column(db.String(200))  # 深度
    size = db.Column(db.String(200))  # 大小
    global_size = db.Column(db.String(200))  # 全局大小
    resolving_power = db.Column(db.String(200))  # 分辨率
    tile_count_list = db.Column(db.String(255))  # 每层的切片个数
    level_count = db.Column(db.Integer)  # 总层数
    chunk_total = db.Column(db.Integer)  # 前端总切片个数
    md5 = db.Column(db.String(255))  # 图片的Md5值
    resolution_x = db.Column(db.String(255))  # x轴分辨率
    resolution_y = db.Column(db.String(255))  # y轴分辨率
    source_lens = db.Column(db.Integer)  # 原放大倍数
    process_flag = db.Column(db.Integer)  # 图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)
    create_by = db.Column(db.Integer, index=True)  # 创建人ID
    create_time = db.Column(db.DateTime, index=True, default=datetime.datetime.now)  # 创建时间
    update_by = db.Column(db.Integer, index=True)  # 更新人ID
    update_time = db.Column(db.DateTime, index=True, default=datetime.datetime.now)  # 最后修改时间


class SubImage(db.Model):
    """
    图像表

    CREATE TABLE `tb_image` (
      `image_id` bigint(11) NOT NULL AUTO_INCREMENT COMMENT '图像id',
      `image_name` varchar(200) DEFAULT NULL COMMENT '图像名称（文件名）',
      `image_path` varchar(255) DEFAULT '' COMMENT '图片的绝对路径',
      `image_url` varchar(200) DEFAULT NULL COMMENT '图像url地址',
      `thumb_url` varchar(255) DEFAULT NULL COMMENT '缩略图url地址',
      `macro_url` varchar(255) DEFAULT NULL COMMENT 'macro图片URL地址',
      `label_url` varchar(255) DEFAULT NULL COMMENT 'label图片URL地址',
      `format` varchar(200) DEFAULT NULL COMMENT '文件格式',
      `width` varchar(200) DEFAULT NULL COMMENT '宽度',
      `height` varchar(200) DEFAULT NULL COMMENT '高度',
      `depth` varchar(200) DEFAULT NULL COMMENT '深度',
      `size` varchar(200) DEFAULT NULL COMMENT '大小',
      `global_size` varchar(200) DEFAULT NULL COMMENT '全局大小',
      `resolving_power` varchar(200) DEFAULT NULL COMMENT '分辨率',
      `tile_count_list` varchar(255) DEFAULT NULL COMMENT '每层的切片个数',
      `level_count` int(11) DEFAULT NULL COMMENT '总层数',
      `chunk_total` int(11) DEFAULT NULL COMMENT '前端总切片个数',
      `md5` varchar(255) DEFAULT NULL COMMENT '图片的Md5值',
      `resolution_x` varchar(255) DEFAULT NULL COMMENT 'x轴分辨率',
      `resolution_y` varchar(255) DEFAULT NULL COMMENT 'y轴分辨率',
      `source_lens` int(255) DEFAULT NULL COMMENT '原放大倍数',
      `process_flag` smallint(6) DEFAULT NULL COMMENT '图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)',
      `create_by` bigint(200) DEFAULT NULL COMMENT '创建人ID',
      `create_time` datetime DEFAULT NULL COMMENT '创建时间',
      `update_by` bigint(255) DEFAULT NULL COMMENT '更新人ID',
      `update_time` datetime DEFAULT NULL COMMENT '更新时间',
      PRIMARY KEY (`image_id`)
    ) ENGINE=InnoDB AUTO_INCREMENT=79 DEFAULT CHARSET=utf8mb4 COMMENT='图像表';

        imageId =  image_id # 图像id
        imageName =  image_name          # 图像名称（文件名）
        imagePath =   image_path              # 图片的绝对路径
        imageUrl =   image_url # 图像url地址
        thumbUrl =  thumb_url # 缩略图url地址
        macroUrl = macro_url  # macro图片URL地址
        labelUrl =  label_url # label图片URL地址
        format = format # 文件格式
        width = width  # 宽度
        height = height  # 高度
        depth =  depth # 深度
        size = size  # 大小
        globalSize = global_size  # 全局大小
        resolvingPower =  resolving_power # 分辨率
        tileCountList =  tile_count_list # 每层的切片个数
        levelCount = level_count # 总层数
        chunkTotal = chunk_total # 前端总切片个数
        md5 = md5  # 图片的Md5值
        resolutionX = resolution_x  # x轴分辨率
        resolutionY = resolution_y  # y轴分辨率
        sourceLens = source_lens # 原放大倍数
        processFlag = process_flag # 图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)
        createBy = create_by # 创建人ID
        createTime =  create_time # 创建时间
        updateBy = update_by  # 更新人ID
        updateTime = update_time  # 最后修改时间


    """
    __tablename__ = 'tb_sub_image'
    image_id = db.Column(db.Integer, primary_key=True)  # 图像id
    parent_image_id = db.Column(db.Integer)   #原始图像ID
    image_name = db.Column(db.String(255))  # 图像名称（文件名）
    image_path = db.Column(db.String(255))  # 图片的绝对路径
    image_url = db.Column(db.String(255))  # 图像url地址
    thumb_url = db.Column(db.String(255))  # 缩略图url地址
    macro_url = db.Column(db.String(255))  # macro图片URL地址
    label_url = db.Column(db.String(255))  # label图片URL地址
    cache_url = db.Column(db.String(255))  # 1024缩略图路径（用于缓存、标注缩略图时需要）
    multiple = db.Column(db.String(255))  # 原图缩到cache图的倍数
    format = db.Column(db.String(100))  # 文件格式
    width = db.Column(db.String(200))  # 宽度
    height = db.Column(db.String(200))  # 高度
    depth = db.Column(db.String(200))  # 深度
    size = db.Column(db.String(200))  # 大小
    global_size = db.Column(db.String(200))  # 全局大小
    resolving_power = db.Column(db.String(200))  # 分辨率
    tile_count_list = db.Column(db.String(255))  # 每层的切片个数
    level_count = db.Column(db.Integer)  # 总层数
    chunk_total = db.Column(db.Integer)  # 前端总切片个数
    md5 = db.Column(db.String(255))  # 图片的Md5值
    resolution_x = db.Column(db.String(255))  # x轴分辨率
    resolution_y = db.Column(db.String(255))  # y轴分辨率
    source_lens = db.Column(db.Integer)  # 原放大倍数
    process_flag = db.Column(db.Integer)  # 图片更新状态(0文件上传未合并,1合并且生成缩略图（可显示）,2文件已经传输（不可见）)
    create_by = db.Column(db.Integer, index=True)  # 创建人ID
    create_time = db.Column(db.DateTime, index=True, default=datetime.datetime.now)  # 创建时间
    update_by = db.Column(db.Integer, index=True)  # 更新人ID
    update_time = db.Column(db.DateTime, index=True, default=datetime.datetime.now)  # 最后修改时间
    viscera_type = db.Column(db.Integer, default=0) #脏器类型
    is_delete = db.Column(db.Integer, default=0) # 是否删除
    remark = db.Column(db.String(256))  # 备注
    image_code = db.Column(db.String(255))  # 图片编号
    parent_image_code = db.Column(db.String(255)) #原始图片编码
    parent_image_name = db.Column(db.String(255)) #原始图片名称
    special_id =  db.Column(db.Integer) # 专题ID
    slice_batch_number = db.Column(db.Integer) #切片批次号 默认为第一批次
    audit_status = db.Column(db.Integer, default=0)  # 审核状态 0：待审核 1：审核通过 2：审核不通过