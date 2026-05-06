# API接口文档

<cite>
**本文档引用的文件**
- [main.py](file://main.py)
- [initapp.py](file://initapp.py)
- [image.py](file://handlers/api/image.py)
- [image.py](file://handlers/apicore/image.py)
- [image.py](file://handlers/apicore/zoomifyer.py)
- [slide_obj_cache.py](file://handlers/apicore/slide_obj_cache.py)
- [image.py](file://logic/image.py)
- [image.py](file://models/image.py)
- [util.py](file://common/util.py)
- [error.py](file://common/error.py)
- [dev.py](file://configs/dev.py)
- [base.py](file://configs/base.py)
- [README.md](file://README.md)
</cite>

## 目录
1. [简介](#简介)
2. [项目结构](#项目结构)
3. [核心组件](#核心组件)
4. [架构总览](#架构总览)
5. [详细组件分析](#详细组件分析)
6. [依赖关系分析](#依赖关系分析)
7. [性能与缓存](#性能与缓存)
8. [认证与权限](#认证与权限)
9. [版本管理与兼容性](#版本管理与兼容性)
10. [客户端集成与最佳实践](#客户端集成与最佳实践)
11. [故障排查](#故障排查)
12. [结论](#结论)

## 简介
本文件为 PACMVS WSI（全切片医学影像）系统提供的完整 RESTful API 接口文档。重点覆盖以下能力：
- 图像列表获取
- 图像详情查询
- 瓦片化图像访问（含伽马校正、颜色增强、ICC色彩管理）
- 图像路径查询与ICCP rofile检测

文档为每个端点提供 HTTP 方法、URL 模式、请求参数、响应格式、状态码说明与错误处理策略；并对瓦片化访问的关键参数（图像ID、瓦片组、层级、行列坐标、图像格式等）进行详细说明。

## 项目结构
系统采用 Flask 应用，路由集中在 handlers/api 下，业务逻辑分层清晰：
- 路由层：handlers/api/image.py
- 业务封装层：handlers/apicore/image.py
- 逻辑层：logic/image.py
- 模型层：models/image.py
- 工具与错误码：common/util.py、common/error.py
- 配置：configs/dev.py、configs/base.py
- 应用入口与初始化：main.py、initapp.py

```mermaid
graph TB
Client["客户端"] --> Flask["Flask 应用<br/>initapp.py"]
Flask --> Routes["路由层<br/>handlers/api/image.py"]
Routes --> APICore["业务封装层<br/>handlers/apicore/image.py"]
APICore --> Logic["逻辑层<br/>logic/image.py"]
Logic --> Models["模型层<br/>models/image.py"]
Routes --> Zoomify["瓦片引擎<br/>handlers/apicore/zoomifyer.py"]
Zoomify --> SlideCache["滑片对象缓存<br/>handlers/apicore/slide_obj_cache.py"]
Flask --> Util["工具与错误码<br/>common/util.py / common/error.py"]
Flask --> Config["配置<br/>configs/dev.py / configs/base.py"]
```

图表来源
- [initapp.py:1-172](file://initapp.py#L1-L172)
- [image.py](file://handlers/api/image.py)
- [image.py](file://handlers/apicore/image.py)
- [image.py](file://handlers/apicore/zoomifyer.py)
- [slide_obj_cache.py](file://handlers/apicore/slide_obj_cache.py)
- [image.py](file://logic/image.py)
- [image.py](file://models/image.py)
- [util.py](file://common/util.py)
- [error.py](file://common/error.py)
- [dev.py](file://configs/dev.py)
- [base.py](file://configs/base.py)

章节来源
- [main.py:1-52](file://main.py#L1-L52)
- [initapp.py:1-172](file://initapp.py#L1-L172)

## 核心组件
- 路由层：负责定义 RESTful 端点、参数解析、响应封装与错误码返回。
- 业务封装层：对列表与详情查询进行分页与过滤封装。
- 逻辑层：与数据库交互，提供图像列表、详情查询等。
- 模型层：ORM 映射 tb_image、tb_sub_image 表。
- 瓦片引擎：基于 openslide 的 Zoomify 实现，支持多格式 WSI 读取、颜色增强、ICC Profile 处理。
- 缓存：SlideCache 用于复用 OpenSlide 对象，减少 IO 与初始化开销。
- 工具与错误码：统一 JSON 响应格式与错误码枚举。

章节来源
- [image.py](file://handlers/api/image.py)
- [image.py](file://handlers/apicore/image.py)
- [image.py](file://handlers/apicore/zoomifyer.py)
- [slide_obj_cache.py](file://handlers/apicore/slide_obj_cache.py)
- [image.py](file://logic/image.py)
- [image.py](file://models/image.py)
- [util.py](file://common/util.py)
- [error.py](file://common/error.py)

## 架构总览
```mermaid
sequenceDiagram
participant C as "客户端"
participant F as "Flask 应用"
participant R as "路由层"
participant AC as "业务封装层"
participant L as "逻辑层"
participant M as "模型层"
participant Z as "瓦片引擎"
participant SC as "滑片缓存"
C->>F : "HTTP 请求"
F->>R : "路由分发"
alt 列表/详情
R->>AC : "调用 get_list/get_detail"
AC->>L : "查询数据库"
L->>M : "ORM 查询"
M-->>L : "结果集"
L-->>AC : "结构化数据"
AC-->>R : "JSON 响应"
R-->>C : "HTTP 响应"
else 瓦片访问
R->>Z : "Zoomifyer.get_tile(...)"
Z->>SC : "尝试缓存命中"
SC-->>Z : "Slide 对象"
Z-->>R : "PIL 图像"
R-->>C : "二进制图像流"
end
```

图表来源
- [image.py](file://handlers/api/image.py)
- [image.py](file://handlers/apicore/image.py)
- [image.py](file://handlers/apicore/zoomifyer.py)
- [slide_obj_cache.py](file://handlers/apicore/slide_obj_cache.py)
- [image.py](file://logic/image.py)
- [image.py](file://models/image.py)

## 详细组件分析

### 图像列表获取
- HTTP 方法：GET
- URL 模式：/api/v1/image/getList
- 功能：分页获取可用图像列表，支持按标题过滤（imageId 参数存在但未启用具体过滤逻辑）。
- 请求参数
  - pageSize：每页条数，默认 10
  - pageNumber：页码，默认 1
  - imageId：图像ID（当前逻辑未使用）
  - imageName：图像名称（当前逻辑未使用）
- 响应数据
  - total：总数
  - images：图像信息数组，包含 imageId、imageName、imagePath、imageUrl、thumbUrl、macroUrl、labelUrl、format、width、height、depth、size、globalSize、resolvingPower、tileCountList、levelCount、chunkTotal、md5、resolutionX、resolutionY、sourceLens、status、createBy、createTime、updateBy、updateTime 等字段
- 状态码
  - 200：成功
  - 400：参数错误（ERROR_PARAMS_INVALID）
- 错误处理
  - 参数解析失败或类型转换异常时返回统一错误码

章节来源
- [image.py](file://handlers/apicore/image.py:13-L37)
- [image.py](file://handlers/api/image.py:56-L58)

### 图像详情查询
- HTTP 方法：GET
- URL 模式：/api/v1/image/{image_id}/getDetail
- 功能：获取单个图像的详细信息。
- 路径参数
  - image_id：图像ID
- 响应数据
  - image：图像信息对象，字段与列表接口一致
- 状态码
  - 200：成功
  - 404：未找到图像
- 错误处理
  - 通过统一响应封装返回

章节来源
- [image.py](file://handlers/apicore/image.py:40-L45)
- [image.py](file://handlers/api/image.py:82-L84)

### 图像详情数据查询
- HTTP 方法：GET
- URL 模式：/api/v1/image/{image_id}/getDetailData
- 功能：获取单个图像的详细信息（不封装统一响应）。
- 路径参数
  - image_id：图像ID
- 响应数据
  - image：图像信息对象
- 状态码
  - 200：成功
  - 404：未找到图像

章节来源
- [image.py](file://handlers/apicore/image.py:48-L50)
- [image.py](file://handlers/api/image.py:87-L89)

### 瓦片化图像访问（基础）
- HTTP 方法：GET
- URL 模式：/api/v1/image/{image_id}/getZoomifyImage
- 功能：根据层级、行列坐标与格式返回单张瓦片。
- 路径参数
  - image_id：图像ID
  - group：瓦片组（注：当前实现未使用该参数）
  - tier：层级（Deep Zoom 层级）
  - col：列索引
  - row：行索引
  - format：图像格式（如 jpg、png），注意：当 format 为 jpg 时内部会转换为 jpeg
- 响应
  - Content-Type：image/{format}
  - 自定义头：Image-Height、Image-Width
  - 二进制图像流
- 状态码
  - 200：成功
  - 400：参数无效
  - 500：内部处理错误
- 错误处理
  - 参数类型转换失败返回参数错误
  - Zoomifyer 处理异常返回错误信息

章节来源
- [image.py](file://handlers/api/image.py:97-L120)

### 瓦片化图像访问（增强版）
- HTTP 方法：GET
- URL 模式：/showTile/{image_table}/{image_id}/{tileGroup}/{tier}-{col}-{row}.{format}
- 功能：支持选择 tb_image 或 tb_sub_image 表，返回指定层级与坐标的瓦片。
- 路径参数
  - image_table：1 表示 tb_image，2 表示 tb_sub_image
  - image_id：图像ID
  - tileGroup：瓦片组（当前实现未使用）
  - tier：层级
  - col：列索引
  - row：行索引
  - format：图像格式（如 jpg、png）
- 响应
  - Content-Type：image/{format}
  - 自定义头：Image-Height、Image-Width
  - 二进制图像流
- 状态码
  - 200：成功
  - 400：参数无效
  - 500：内部处理错误
- 错误处理
  - 参数解析失败返回参数错误
  - 文件路径查询失败返回“no file”
  - Zoomifyer 处理异常返回错误信息

章节来源
- [image.py](file://handlers/api/image.py:146-L201)

### 瓦片化图像访问（伽马校正）
- HTTP 方法：GET
- URL 模式：/showTileGam/{image_table}/{image_id}/{gam}/{color_enhance}/{tileGroup}/{tier}-{col}-{row}.{format}
- 功能：支持伽马校正与颜色增强（当图像为 svs/stsvs/stroi 且开启颜色增强时应用 ICC 转换）。
- 路径参数
  - image_table：1 表示 tb_image，2 表示 tb_sub_image
  - image_id：图像ID
  - gam：伽马值（浮点数，1 表示不处理）
  - color_enhance：颜色增强开关（整数）
  - tileGroup：瓦片组（当前实现未使用）
  - tier：层级
  - col：列索引
  - row：行索引
  - format：图像格式（如 jpg、png）
- 响应
  - Content-Type：image/{format}
  - 自定义头：Image-Height、Image-Width
  - 二进制图像流
- 状态码
  - 200：成功
  - 400：参数无效
  - 500：内部处理错误
- 错误处理
  - 参数解析失败返回参数错误
  - 文件路径查询失败返回错误
  - Zoomifyer 处理异常返回错误

章节来源
- [image.py](file://handlers/api/image.py:206-L271)

### 瓦片化图像访问（伽马校正+反相）
- HTTP 方法：GET
- URL 模式：/showTileGamInv/{image_table}/{image_id}/{gam}/{color_enhance}/{tileGroup}/{tier}-{col}-{row}.{format}
- 功能：在伽马校正基础上对图像进行反相处理。
- 路径参数
  - image_table：1 表示 tb_image，2 表示 tb_sub_image
  - image_id：图像ID
  - gam：伽马值（浮点数，1 表示不处理）
  - color_enhance：颜色增强开关（整数）
  - tileGroup：瓦片组（当前实现未使用）
  - tier：层级
  - col：列索引
  - row：行索引
  - format：图像格式（如 jpg、png）
- 响应
  - Content-Type：image/{format}
  - 自定义头：Image-Height、Image-Width
  - 二进制图像流
- 状态码
  - 200：成功
  - 400：参数无效
  - 500：内部处理错误
- 错误处理
  - 参数解析失败返回参数错误
  - 文件路径查询失败返回错误
  - Zoomifyer 处理异常返回错误

章节来源
- [image.py](file://handlers/api/image.py:275-L340)

### ICC Profile 检测
- HTTP 方法：GET
- URL 模式：/get_has_iccprofile/{image_table}/{image_id}/
- 功能：检测图像是否包含 ICC Profile。
- 路径参数
  - image_table：1 表示 tb_image，2 表示 tb_sub_image
  - image_id：图像ID
- 响应数据
  - code：200 表示成功，500 表示无文件
  - message：描述信息
  - data：布尔值，true/false
- 状态码
  - 200：成功
  - 500：无文件或检测失败
- 错误处理
  - 参数解析失败返回参数错误
  - 文件路径查询失败返回错误
  - 检测异常返回 false

章节来源
- [image.py](file://handlers/api/image.py:421-L455)

### 瓦片参数规范与取值范围
- 图像ID（image_id）
  - 类型：整数
  - 作用：定位数据库中的图像记录
- 瓦片组（tileGroup）
  - 类型：字符串
  - 作用：当前实现未使用，可忽略
- 层级（tier）
  - 类型：整数
  - 取值范围：[0, level_count-1]，其中 level_count 来自 Zoomifyer.level_count
- 列坐标（col）
  - 类型：整数
  - 取值范围：[0, tier_tiles[tier][0]-1]，tier_tiles 由 ZoomifyGenerator.tier_tiles 提供
- 行坐标（row）
  - 类型：整数
  - 取值范围：[0, tier_tiles[tier][1]-1]，tier_tiles 由 ZoomifyGenerator.tier_tiles 提供
- 图像格式（format）
  - 支持：jpg、png 等（内部会将 jpg 转换为 jpeg）
  - Content-Type：image/{format}

章节来源
- [image.py](file://handlers/apicore/zoomifyer.py:285-L480)
- [image.py](file://handlers/api/image.py:146-L201)

### 请求与响应示例

- 成功示例（图像列表）
  - 请求：GET /api/v1/image/getList?pageNumber=1&pageSize=10
  - 响应：{
      "code": 0,
      "msg": "OK",
      "data": {
        "total": 120,
        "images": [
          {
            "imageId": 1001,
            "imageName": "example.svs",
            "imagePath": "/path/to/example.svs",
            "imageUrl": "http://.../showTile/1/1001/TileGroup0/0-0-0.jpg",
            "format": "svs",
            "width": "10000",
            "height": "8000",
            "levelCount": 5,
            "tileCountList": "[...]",
            "resolutionX": "0.25",
            "resolutionY": "0.25"
          }
        ]
      }
    }

- 成功示例（瓦片访问）
  - 请求：GET /showTile/1/1001/TileGroup0/2-15-22.jpg
  - 响应：HTTP 200，Content-Type: image/jpeg，二进制图像流

- 失败示例（参数错误）
  - 请求：GET /showTile/1/abc/TileGroup0/2-15-22.jpg
  - 响应：{
      "code": 10000,
      "msg": "参数错误"
    }

- 失败示例（文件不存在）
  - 请求：GET /showTile/1/9999/TileGroup0/2-15-22.jpg
  - 响应：{
      "code": 500,
      "msg": "No File"
    }

章节来源
- [image.py](file://handlers/apicore/image.py:13-L37)
- [image.py](file://handlers/api/image.py:146-L201)
- [error.py:13](file://common/error.py#L13)

## 依赖关系分析
- 路由层依赖业务封装层与瓦片引擎；业务封装层依赖逻辑层；逻辑层依赖模型层与数据库。
- 瓦片引擎依赖 openslide、Pillow、numpy、tifffile 等库；颜色增强依赖 ICC Profile。
- 缓存层通过 SlideCache 复用 Zoomifyer 实例，降低重复初始化成本。

```mermaid
graph LR
Routes["路由层<br/>handlers/api/image.py"] --> APICore["业务封装层<br/>handlers/apicore/image.py"]
APICore --> Logic["逻辑层<br/>logic/image.py"]
Logic --> Models["模型层<br/>models/image.py"]
Routes --> Zoomify["瓦片引擎<br/>handlers/apicore/zoomifyer.py"]
Zoomify --> SlideCache["滑片缓存<br/>handlers/apicore/slide_obj_cache.py"]
Routes --> Util["工具与错误码<br/>common/util.py / common/error.py"]
```

图表来源
- [image.py](file://handlers/api/image.py)
- [image.py](file://handlers/apicore/image.py)
- [image.py](file://handlers/apicore/zoomifyer.py)
- [slide_obj_cache.py](file://handlers/apicore/slide_obj_cache.py)
- [image.py](file://logic/image.py)
- [image.py](file://models/image.py)
- [util.py](file://common/util.py)
- [error.py](file://common/error.py)

## 性能与缓存
- 滑片对象缓存：SlideCache 使用固定容量的双向队列，命中时移动至末尾，未命中时淘汰最旧项，提升重复访问性能。
- 响应缓存：部分瓦片接口使用装饰器对响应进行缓存（public=True，max_age=3600），减少重复请求。
- 颜色增强：ICC Profile 转换仅在需要时加载并缓存，避免重复 IO。

章节来源
- [slide_obj_cache.py:13-59](file://handlers/apicore/slide_obj_cache.py#L13-L59)
- [image.py](file://handlers/api/image.py:147)
- [image.py](file://handlers/apicore/zoomifyer.py:95-L112)

## 认证与权限
- 内部调用鉴权：提供 check_intra_api_key 与 check_crm_api_key 装饰器，要求请求头携带 APIKEY 并与配置一致，否则返回未授权调用。
- 外部认证：当前路由层未强制要求外部 API 认证；如需接入外部认证，可在路由层增加装饰器或中间件。
- 速率限制：当前未实现全局速率限制策略；建议在网关或反向代理层配置限流。

章节来源
- [util.py:302-339](file://common/util.py#L302-L339)

## 版本管理与兼容性
- 版本前缀：/api/v1/，便于后续升级与向后兼容。
- 向后兼容：当前未发现破坏性变更；新增端点建议保持相同响应结构，避免破坏既有客户端。
- 迁移指南：若未来调整响应字段，建议在新版本端点中提供过渡期的双轨支持，并在文档中标注废弃时间。

章节来源
- [image.py](file://handlers/api/image.py:56-L58)
- [image.py](file://handlers/api/image.py:82-L89)
- [image.py](file://handlers/api/image.py:146-L201)

## 客户端集成与最佳实践
- 基础访问
  - 列表：GET /api/v1/image/getList?pageNumber=1&pageSize=20
  - 详情：GET /api/v1/image/{image_id}/getDetail
  - 瓦片：GET /showTile/{image_table}/{image_id}/TileGroup0/{tier}-{col}-{row}.jpg
- 参数校验
  - 严格校验 tier、col、row 的取值范围，避免越界导致异常
  - format 传入小写，jpg 会被自动转换为 jpeg
- 缓存策略
  - 利用响应缓存装饰器，合理设置 max_age
  - 对于高频访问的瓦片，建议客户端侧做本地缓存
- 错误处理
  - 对于 400/500 错误，建议重试一次并记录日志
- 安全
  - 若对外暴露，建议在网关层增加 APIKEY 校验与限流

章节来源
- [image.py](file://handlers/api/image.py:146-L201)
- [util.py:302-339](file://common/util.py#L302-L339)

## 故障排查
- 常见问题
  - 参数错误：检查 tier、col、row、format、image_id 是否为有效整数
  - 文件不存在：确认 image_id 对应的文件路径是否正确，以及 image_table 选择是否正确
  - Zoomifyer 处理错误：检查图像格式是否受支持，openslide 库是否正确安装
- 日志
  - 使用统一日志记录器记录异常堆栈，便于定位问题
- 错误码
  - 10000：参数错误
  - 500：系统错误或文件/处理异常

章节来源
- [image.py](file://handlers/api/image.py:146-L201)
- [log.py:67-84](file://common/log.py#L67-L84)
- [error.py:13](file://common/error.py#L13)

## 结论
本 API 文档覆盖了 PACMVS WSI 系统的核心能力：图像列表、详情与瓦片化访问。通过明确的参数规范、响应格式与错误处理策略，客户端可稳定集成。建议在生产环境中配合网关层的安全与限流策略，并持续关注瓦片引擎的性能优化与缓存策略。