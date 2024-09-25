import openslide,os
import math
from io import BytesIO
import os, json
from PIL import Image
import numpy as np
from PIL import ImageCms
import tifffile
from collections import deque
from handlers.apicore.zoomifyer import Zoomifyer
from common.log import debug_logger

class SlideCache(object):
    def __init__(self):
        capacity = 30
        self.capacity = capacity 
        self.paths = deque(maxlen=capacity)  # 保存路径的deque
        self.path_to_slide = {}  # 存储路径到对象的映射，以便快速查找

    def get(self, image_path):
        """从缓存中获取 OpenSlide 对象，如果不在缓存中则返回 None"""
        if image_path in self.path_to_slide:
            # 如果已经在缓存中，移除并重新插入
            slide = self.path_to_slide.pop(image_path)
            self.paths.remove(image_path)
            self.paths.append(image_path)
            self.path_to_slide[image_path] = slide
            return slide
        return None

    def put(self, image_path):
        """将 OpenSlide 对象放入缓存中，如果超过容量则移除最早的对象"""
        if image_path not in self.path_to_slide:
            slide = Zoomifyer(image_path)
            self.path_to_slide[image_path] = slide
            
            # 移除重复路径
            while image_path in self.paths:
                self.paths.remove(image_path)
            # 如果缓存已满，移除最早的路径
            if len(self.paths) >= self.capacity:
                oldest_path = self.paths.popleft()
                if oldest_path in self.path_to_slide:
                    del self.path_to_slide[oldest_path]
            # 添加新的路径
            self.paths.append(image_path)
            
            
            # if len(self.paths) < self.capacity:
            #     self.paths.append(image_path)
            # else:
            #     oldest_path = self.paths.popleft()
            #     if self.path_to_slide.get(oldest_path):
            #         del self.path_to_slide[oldest_path]
            #     self.paths.append(image_path)

    def size(self):
        """返回当前缓存中的对象数量"""
        return len(self.paths)
