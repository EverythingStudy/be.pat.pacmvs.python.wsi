# -*- coding: utf-8 -*-
from __future__ import division
import math
from io import BytesIO
import os, json
from PIL import Image

import numpy as np
from PIL import ImageCms
import tifffile

if os.name == 'nt':
    _dll_path = os.getenv('OPENSLIDE_PATH')
    if _dll_path is not None:
        if hasattr(os, 'add_dll_directory'):
            # Python >= 3.8
            with os.add_dll_directory(_dll_path):
                import openslide
        else:
            # Python < 3.8
            _orig_path = os.environ.get('PATH', '')
            os.environ['PATH'] = _orig_path + ';' + _dll_path
            import openslide

            os.environ['PATH'] = _orig_path
else:
    import openslide

from openslide import ImageSlide, open_slide


def has_ICCProfile(image_path):
    try:
        with tifffile.TiffFile(image_path) as tif:
            tag = tif.pages[0].tags[34675]
            if tag:
                return True
            else:
                return False
    except Exception as e:
        print(f'获取图像【{image_path}】的ICCProfile失败!')
        return False


class Zoomifyer(object): 

    """" 利用zoomify处理图像，返回一个tile的二进制文件 """
    def __init__(self,image_path):
        self.image_path = image_path
        temp_image_name = os.path.split(image_path)[1]
        self.image_format = os.path.splitext(temp_image_name)[1]  # 获取图像文件后缀  
        self.icc_profile = None  # 初始化 icc_profile 属性          
        try:     
            self.slide = openslide.OpenSlide(image_path)
        except:
            self.slide = openslide.open_slide(image_path)
        

    @property
    def level_count(self):
        # 图像原始level的数量，Levels are numbered from 0 (highest resolution) to level_count - 1 (lowest resolution).
        return self.slide.level_count       

    @property
    def dimentions(self):
        # 图像level 0 的宽高像素值（width,height）
        return self.slide.dimensions

    @property
    def level_dimensions(self):
        # 图像各层的宽高像素值，A list of (width, height) tuples, one for each level of the slide.
        return self.slide.level_dimensions

    @property
    def level_downsamples(self):
        # 图像各层的向下采样率，A list of downsample factors for each level of the slide.
        return self.slide.level_downsamples

    @property
    def properties(self):
        # 图像的元数据
        return self.slide.properties

    @property
    def associated_images(self):
        # 将原图像以PIL.Image对象返回，This is a map: image name -> PIL.Image.      
        return self.slide.associated_images  

    @property
    def image_size(self):
        size = os.path.getsize(self.image_path)
        size = math.ceil(size/(1024*1024))  # 单位MB  
        return size   

    def load_icc_profile(self):
        """加载并缓存 ICC 配置文件"""
        if self.icc_profile is None:
            with tifffile.TiffFile(self.image_path) as tif:
                tag = tif.pages[0].tags[34675]
                f = BytesIO(tag.value)
                self.icc_profile = ImageCms.ImageCmsProfile(f)

    def enhance_color(self, tile_pixel):
        """对图像进行颜色增强"""
        if self.icc_profile is None:
            self.load_icc_profile()
        # 颜色空间转换
        rgbp = ImageCms.createProfile("sRGB")
        icc2rgb = ImageCms.buildTransformFromOpenProfiles(self.icc_profile, rgbp, "RGB", "RGB")
        result = ImageCms.applyTransform(tile_pixel, icc2rgb)
        result = np.asarray(result)
        return Image.fromarray(result)

    def get_tile(self, tier, col, row, color_enhance=0):       
        # 读取WSI图片               
        zoomify_slide = ZoomifyGenerator(self.slide)        
        # 获取指定的tile_pixel
        tile_pixel =  zoomify_slide.get_tile(tier,(col,row)) 
        self.tile = tile_pixel
        # 将tile_pixel转换为tile_byte        

        # if color_enhance == 1 and self.image_format.lower() in (".svs", ".stsvs", ".stroi"):
        #     with tifffile.TiffFile(self.image_path) as tif:
        #         tag = tif.pages[0].tags[34675]
        #         f = BytesIO(tag.value)
        #     prf = ImageCms.ImageCmsProfile(f)
        #     img = tile_pixel.convert("RGB")
        #     rgbp = ImageCms.createProfile("sRGB")
        #     icc2rgb = ImageCms.buildTransformFromOpenProfiles(prf, rgbp, "RGB", "RGB")
        #     result = ImageCms.applyTransform(img, icc2rgb)
        #     result = np.asarray(result)
        #     tile_pixel = Image.fromarray(result)
        
        if color_enhance == 1 and self.image_format.lower() in (".svs", ".stsvs", ".stroi"):
            tile_pixel = self.enhance_color(tile_pixel)
        
        return tile_pixel
    
    def get_thumb(self, width=None, height=None):        
        # 返回图像缩略图，size：the maximum size of the thumbnail as a (width, height) tuple        
        # 获取原图像的宽高比
        slide_width = self.slide.dimensions[0]
        slide_height = self.slide.dimensions[1]
        # 根据图像宽高比，设置缩略图的高度
        if width:
            height = (slide_height / slide_width) * width
        else:
            width = (slide_width / slide_height) * height
        # height = (slide_height / slide_width) * width
        # 得到缩略图的大小
        size = (width,height)        
        thumb = self.slide.get_thumbnail(size)
        return thumb

    def get_best_level_for_downsample(self, downsample):
        # 在给定采样率downsample下，返回最好的展示层，Return the best level for displaying the given downsample. 
        # downsample: 数据类型为float      
        return self.slide.get_best_level_for_downsample(downsample)

    def read_region(self, location, level, size):
        # 返回相应范围的PIL.Image对象        
        # location: (x, y) tuple giving the top left pixel in the level 0 reference frame.
        # level: the level number.
        # size: (width, height) tuple giving the region size
        return self.slide.read_region(location,level,size) 

    def get_slice_info(self):
        
        # 获取图像的元数据           
        properties = self.slide.properties

        # 获取图像的像素宽度，高度
        image_width = properties.get('openslide.level[0].width',None)
        image_height = properties.get('openslide.level[0].height',None)

        # 获取图像的分辨率
        resolution_x = properties.get('openslide.mpp-x',None)
        resolution_y = properties.get('openslide.mpp-y',None)        

        # 获取图像的扫描面积并换算单位为mm
        scan_area_x = int(image_width)*float(resolution_x)/1000
        scan_area_y = int(image_height)*float(resolution_y)/1000
        scan_area_x = format(scan_area_x,'.2f')  # 保留两位小数点
        scan_area_y = format(scan_area_y,'.2f')  # 保留两位小数点

        # 分辨率的nm/pixel,并保留两位小数点
        # resolution_x = format(float(resolution_x)*1000,'.2f')
        # resolution_y = format(float(resolution_y)*1000,'.2f')    
        
        # 图像元数据信息
        if self.image_format == '.ndpi':
            slice_info = {
                "scan_time": properties.get('tiff.DateTime',None),                
                "scan_area_x":scan_area_x,
                "scan_area_y":scan_area_y,
                "image_width":image_width,
                "image_height":image_height,
                "resolution_x":resolution_x,
                "resolution_y":resolution_y,               
                "source_lens": properties.get('hamamatsu.SourceLens',None),
                "scanner_manufacturer": properties.get('tiff.Make',None),
                "scanner_model": properties.get('tiff.Model',None),
                "scanner_number": properties.get('tiff.Software',None),            
            }
        elif self.image_format == '.svs':
            day, month, year = properties.get('aperio.Date',None).split('/')
            date = f"{year}-{month}-{day}"
            scanner_model = properties.get('tiff.ImageDescription',None).split("\n")[0]
            slice_info = {
                "scan_time": date+' '+properties.get('aperio.Time',None),
                "scan_area_x":scan_area_x,
                "scan_area_y":scan_area_y,
                "image_width":image_width,
                "image_height":image_height,
                "resolution_x":resolution_x,
                "resolution_y":resolution_y,                
                "source_lens": properties.get('aperio.AppMag',None),
                "scanner_manufacturer": properties.get('openslide.vendor',None),
                "scanner_model": scanner_model,
                "scanner_number": properties.get('aperio.ScanScope ID',None),            
            }

        elif self.image_format == '.mrxs': 
            slice_info = {
                "scan_area_x":scan_area_x,
                "scan_area_y":scan_area_y,
                "image_width":self.slide.dimensions[0],
                "image_height":self.slide.dimensions[1],
                "resolution_x":resolution_x,
                "resolution_y":resolution_y,
                "source_lens": "40",
            }
        # 转换为json对象
        slice_info = json.dumps(slice_info)        
        return slice_info   
     
    
    # def get_properties_csv(self,image_name):
    #     # 获取图像的元数据           
    #     properties = self.slide.properties
    #     KEY = []
    #     VALUE = []
    #     for i in properties:
    #         KEY.append(i)
    #         VALUE.append(properties[i])
    #     # 以键值对形式生成csv文件
    #     image_properties = pd.DataFrame({"KEY": KEY, "VALUE": VALUE})
    #     image_properties.to_csv(f"/worker/static/csv/{image_name}.csv", index=False, sep=',')
        
        

    def get_quickmark(self):
    
         # 获取图像的玻片实物缩略图
        associated_images = self.slide.associated_images
        if 'label' in associated_images:
            image = associated_images['label'].convert('RGB')         

        elif 'macro' in associated_images:
            image = associated_images['macro'].convert('RGB')
            if self.image_format == '.ndpi':
                box = (0,0,365,418)  # 对图像进行裁切，只留二维码相关图像
                image = image.crop(box)
        else:
            return None
        return image
        


    

    
                

def tile_piexl_to_byte(tile_pixel, format):
    # 将tile_pixel转换为tile_byte           
    buf = BytesIO()
    tile_pixel.save(buf, format, quality=75)        
    resp_byte = buf.getvalue()
    del buf
    return resp_byte

  
    
class ZoomifyGenerator(object):
    """Generates Deep Zoom tiles and metadata."""

    BOUNDS_OFFSET_PROPS = (openslide.PROPERTY_NAME_BOUNDS_X,
                openslide.PROPERTY_NAME_BOUNDS_Y)
    BOUNDS_SIZE_PROPS = (openslide.PROPERTY_NAME_BOUNDS_WIDTH,
                openslide.PROPERTY_NAME_BOUNDS_HEIGHT)

    def __init__(self, osr, tile_size=256, overlap=0, limit_bounds=False):
        """Create a DeepZoomGenerator wrapping an OpenSlide object.
        osr:          a slide object.
        tile_size:    the width and height of a single tile.  For best viewer
                      performance, tile_size + 2 * overlap should be a power
                      of two.
        overlap:      the number of extra pixels to add to each interior edge
                      of a tile.
        limit_bounds: True to render only the non-empty slide region."""

        # We have four coordinate planes:
        # - Row and column of the tile within the Deep Zoom level (t_)
        # - Pixel coordinates within the Deep Zoom level (z_)
        # - Pixel coordinates within the slide level (l_)
        # - Pixel coordinates within slide level 0 (l0_)

        self._osr = osr
        self._z_t_downsample = tile_size
        self._z_overlap = overlap
        self._limit_bounds = limit_bounds

        # Precompute dimensions
        # Slide level and offset
        if limit_bounds:
            # Level 0 coordinate offset
            self._l0_offset = tuple(int(osr.properties.get(prop, 0))
                        for prop in self.BOUNDS_OFFSET_PROPS)
            # Slide level dimensions scale factor in each axis
            size_scale = tuple(int(osr.properties.get(prop, l0_lim)) / l0_lim
                        for prop, l0_lim in zip(self.BOUNDS_SIZE_PROPS,
                        osr.dimensions))
            # Dimensions of active area
            self._l_dimensions = tuple(tuple(int(math.ceil(l_lim * scale))
                        for l_lim, scale in zip(l_size, size_scale))
                        for l_size in osr.level_dimensions)
        else:
            self._l_dimensions = osr.level_dimensions
            self._l0_offset = (0, 0)
        self._l0_dimensions = self._l_dimensions[0]
        # Deep Zoom level
        z_size = self._l0_dimensions
        z_dimensions = [z_size]
        while z_size[0] > 256 or z_size[1] > 256:
            z_size = tuple(max(1, int(math.ceil(z / 2))) for z in z_size)
            z_dimensions.append(z_size)
        self._z_dimensions = tuple(reversed(z_dimensions))
        # Tile
        tiles = lambda z_lim: int(math.ceil(z_lim / self._z_t_downsample))
        self._t_dimensions = tuple((tiles(z_w), tiles(z_h))
                    for z_w, z_h in self._z_dimensions)

        # Deep Zoom level count
        self._dz_levels = len(self._z_dimensions)

        # Total downsamples for each Deep Zoom level
        l0_z_downsamples = tuple(2 ** (self._dz_levels - dz_level - 1)
                    for dz_level in range(self._dz_levels))

        # Preferred slide levels for each Deep Zoom level
        self._slide_from_dz_level = tuple(
                    self._osr.get_best_level_for_downsample(d)
                    for d in l0_z_downsamples)

        # Piecewise downsamples
        self._l0_l_downsamples = self._osr.level_downsamples
        self._l_z_downsamples = tuple(
                    l0_z_downsamples[dz_level] /
                    self._l0_l_downsamples[self._slide_from_dz_level[dz_level]]
                    for dz_level in range(self._dz_levels))

        # Slide background color
        self._bg_color = '#' + self._osr.properties.get(
                        openslide.PROPERTY_NAME_BACKGROUND_COLOR, 'ffffff')

    def __repr__(self):
        return '%s(%r, tile_size=%r, overlap=%r, limit_bounds=%r)' % (
                self.__class__.__name__, self._osr, self._z_t_downsample,
                self._z_overlap, self._limit_bounds)

    @property
    def tier_count(self):
        """The number of Deep Zoom levels in the image."""
        return self._dz_levels

    @property
    def tier_tiles(self):
        """A list of (tiles_x, tiles_y) tuples for each Deep Zoom level."""
        return self._t_dimensions

    @property
    def tier_dimensions(self):
        """A list of (pixels_x, pixels_y) tuples for each Deep Zoom level."""
        return self._z_dimensions

    @property
    def tile_count(self):
        """The total number of Deep Zoom tiles in the image."""
        return sum(t_cols * t_rows for t_cols, t_rows in self._t_dimensions)

    def get_tile(self, level, address):
        """Return an RGB PIL.Image for a tile.
        level:     the Deep Zoom level.
        address:   the address of the tile within the level as a (col, row)
                   tuple."""

        # Read tile
        args, z_size = self._get_tile_info(level, address)
        tile = self._osr.read_region(*args)

        # Apply on solid background
        bg = Image.new('RGB', tile.size, self._bg_color)
        tile = Image.composite(tile, bg, tile)

        # Scale to the correct size
        if tile.size != z_size:
            tile.thumbnail(z_size, Image.ANTIALIAS)

        return tile

    def _get_tile_info(self, dz_level, t_location):
        # Check parameters
        # 验证请求的图层（dz_level） 在图像所有图层内（self._dz_levels）
        if dz_level < 0 or dz_level >= self._dz_levels:
            raise ValueError("Invalid level")
        # 验证tile的行、列在图像行、列范围内
        for t, t_lim in zip(t_location, self._t_dimensions[dz_level]):
            if t < 0 or t >= t_lim:
                raise ValueError("Invalid address")

        # Get preferred slide level
        slide_level = self._slide_from_dz_level[dz_level]  # 获取最优的切片图层

        # Calculate top/left and bottom/right overlap
        z_overlap_tl = tuple(self._z_overlap * int(t != 0)  # 计算图像叠加层的左上角坐标
                    for t in t_location)
        z_overlap_br = tuple(self._z_overlap * int(t != t_lim - 1) # 计算图像叠加层的右上角坐标
                    for t, t_lim in
                    zip(t_location, self.tier_tiles[dz_level]))

        # Get final size of the tile
        z_size = tuple(min(self._z_t_downsample,
                    z_lim - self._z_t_downsample * t) + z_tl + z_br
                    for t, z_lim, z_tl, z_br in
                    zip(t_location, self._z_dimensions[dz_level],
                    z_overlap_tl, z_overlap_br))

        # Obtain the region coordinates
        z_location = [self._z_from_t(t) for t in t_location]
        l_location = [self._l_from_z(dz_level, z - z_tl)
                    for z, z_tl in zip(z_location, z_overlap_tl)]
        # Round location down and size up, and add offset of active area
        l0_location = tuple(int(self._l0_from_l(slide_level, l) + l0_off)
                    for l, l0_off in zip(l_location, self._l0_offset))
        l_size = tuple(int(min(math.ceil(self._l_from_z(dz_level, dz)),
                    l_lim - math.ceil(l)))
                    for l, dz, l_lim in
                    zip(l_location, z_size, self._l_dimensions[slide_level]))

        # Return read_region() parameters plus tile size for final scaling
        return ((l0_location, slide_level, l_size), z_size)

    def _l0_from_l(self, slide_level, l):
        return self._l0_l_downsamples[slide_level] * l

    def _l_from_z(self, dz_level, z):
        return self._l_z_downsamples[dz_level] * z

    def _z_from_t(self, t):
        return self._z_t_downsample * t
    
    def get_tile_coordinates(self, level, address):
        """Return the OpenSlide.read_region() arguments for the specified tile.
        Most users should call get_tile() rather than calling
        OpenSlide.read_region() directly.
        level:     the Deep Zoom level.
        address:   the address of the tile within the level as a (col, row)
                   tuple."""
        return self._get_tile_info(level, address)[0]

    def get_tile_dimensions(self, level, address):
        """Return a (pixels_x, pixels_y) tuple for the specified tile.
        level:     the Deep Zoom level.
        address:   the address of the tile within the level as a (col, row)
                   tuple."""
        return self._get_tile_info(level, address)[1]

 
