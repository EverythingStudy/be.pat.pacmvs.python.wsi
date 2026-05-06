# Docker容器化部署

<cite>
**本文引用的文件**
- [Dockerfile](file://Dockerfile)
- [build_image.sh](file://build_image.sh)
- [uwsgi.ini](file://uwsgi.ini)
- [requirements.txt](file://requirements/requirements.txt)
- [cmd.txt](file://requirements/cmd.txt)
- [main.py](file://main.py)
- [initapp.py](file://initapp.py)
- [dev.py](file://configs/dev.py)
- [prod.py](file://configs/prod.py)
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
7. [性能考虑](#性能考虑)
8. [故障排除指南](#故障排除指南)
9. [结论](#结论)
10. [附录](#附录)

## 简介
本文件面向PACMVS WSI系统（数字切片与图像处理）的Docker容器化部署，围绕Dockerfile构建流程、OpenSlide库安装配置、Python依赖安装顺序与版本控制、镜像构建脚本功能与使用方法、容器运行时配置（端口映射、环境变量、卷挂载）、完整部署命令示例与最佳实践、健康检查与资源限制、以及常见问题排查进行系统化说明。目标是帮助运维与开发人员快速、稳定地完成容器化部署。

## 项目结构
该仓库采用“应用代码+配置+构建脚本”的组织方式，Dockerfile位于根目录，构建脚本与运行配置也位于根目录；Python依赖清单位于requirements目录；WSI处理相关动态库位于openslide-so目录；运行时通过uWSGI启动Flask应用。

```mermaid
graph TB
A["Dockerfile"] --> B["工作目录 /staitech-openslide-python"]
B --> C["应用源码<br/>common/ configs/ handlers/ logic/ models/"]
B --> D["主程序入口 main.py"]
B --> E["WSI动态库 openslide-so/"]
B --> F["uWSGI配置 uwsgi.ini"]
B --> G["Python依赖 requirements/requirements.txt"]
H["build_image.sh"] --> I["镜像构建与推送"]
J["README.md"] --> K["容器运行示例与环境变量说明"]
```

图表来源
- [Dockerfile:1-59](file://Dockerfile#L1-L59)
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [requirements/requirements.txt:1-58](file://requirements/requirements.txt#L1-L58)
- [build_image.sh:1-19](file://build_image.sh#L1-L19)
- [README.md:27-30](file://README.md#L27-L30)

章节来源
- [Dockerfile:1-59](file://Dockerfile#L1-L59)
- [build_image.sh:1-19](file://build_image.sh#L1-L19)
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [requirements/requirements.txt:1-58](file://requirements/requirements.txt#L1-L58)
- [README.md:27-30](file://README.md#L27-L30)

## 核心组件
- 基础镜像与工作目录
  - 基于官方Python 3.9镜像，创建工作目录并复制全部源码。
- OpenSlide库安装
  - 将openslide-so目录拷贝至系统库路径，并执行ldconfig刷新库缓存。
- Python依赖安装
  - 先复制requirements.txt到临时位置，再按指定顺序安装Flask、uWSGI、numpy、tifffile等核心依赖，最后安装requirements.txt中的完整依赖集合。
- 应用启动
  - 默认CMD通过uWSGI以uwsgi.ini配置启动，监听0.0.0.0:5000。
- 构建脚本
  - 自动登录Harbor私有仓库，按时间戳生成版本号，构建、推送并清理中间镜像。

章节来源
- [Dockerfile:1-59](file://Dockerfile#L1-L59)
- [requirements/requirements.txt:1-58](file://requirements/requirements.txt#L1-L58)
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [build_image.sh:1-19](file://build_image.sh#L1-L19)

## 架构总览
容器内运行架构由uWSGI承载Flask应用，应用通过initapp.py按环境变量加载配置，访问数据库与缓存等外部服务。

```mermaid
graph TB
subgraph "容器"
U["uWSGI 进程"]
F["Flask 应用 application"]
M["main.py 入口"]
I["initapp.py 配置加载"]
Cfg["configs/*.py 环境配置"]
Ext["外部服务<br/>MySQL/Redis/Nacos"]
end
U --> F
F --> M
I --> F
I --> Cfg
F --> Ext
```

图表来源
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [main.py:10-17](file://main.py#L10-L17)
- [initapp.py:46-54](file://initapp.py#L46-L54)
- [dev.py:8-22](file://configs/dev.py#L8-L22)
- [prod.py:8-22](file://configs/prod.py#L8-L22)

## 详细组件分析

### Dockerfile构建流程
- 基础镜像与工作目录
  - 选择Python 3.9作为基础镜像，创建工作目录并复制全部源码。
- OpenSlide库安装
  - 将openslide-so目录复制到/usr/lib，随后执行ldconfig使系统识别新库。
- 依赖安装顺序与版本控制
  - 先安装Flask、uWSGI、numpy、tifffile等必要依赖，再安装requirements.txt中的完整依赖集合，确保核心功能优先可用。
- 应用启动
  - CMD通过uWSGI以uwsgi.ini配置启动，监听0.0.0.0:5000。

```mermaid
flowchart TD
Start(["开始构建"]) --> Base["选择基础镜像 python:3.9"]
Base --> Workdir["创建工作目录 /staitech-openslide-python"]
Workdir --> CopySrc["复制源码到工作目录"]
CopySrc --> CopyLib["复制 openslide-so 到 /usr/lib"]
CopyLib --> Ldconfig["执行 ldconfig 刷新库缓存"]
Ldconfig --> InstallDeps["安装Flask/uWSGI/numpy/tifffile"]
InstallDeps --> InstallReq["安装 requirements.txt 中的依赖"]
InstallReq --> Cmd["设置默认启动命令 uWSGI"]
Cmd --> End(["构建完成"])
```

图表来源
- [Dockerfile:1-59](file://Dockerfile#L1-L59)

章节来源
- [Dockerfile:1-59](file://Dockerfile#L1-L59)

### 构建脚本 build_image.sh 功能与使用
- 功能概述
  - 登录私有仓库（Harbor），自动生成带时间戳的版本号，构建镜像、推送并清理中间产物。
- 使用方法
  - 在项目根目录执行脚本，确保已配置仓库地址、用户名与密码。
- 版本策略
  - 固定主版本号与时间戳组合，便于追踪与回滚。

```mermaid
flowchart TD
S(["开始"]) --> Login["docker login 私有仓库"]
Login --> Version["生成版本号 v{VERSION}-{TIMESTAMP}"]
Version --> Build["docker build 构建镜像"]
Build --> Push["docker push 推送镜像"]
Push --> Rmi["docker rmi 清理中间镜像"]
Rmi --> E(["结束"])
```

图表来源
- [build_image.sh:1-19](file://build_image.sh#L1-L19)

章节来源
- [build_image.sh:1-19](file://build_image.sh#L1-L19)

### uWSGI运行时配置
- 监听地址与端口
  - uWSGI监听0.0.0.0:5000，可通过容器端口映射对外暴露。
- 并发模型
  - 设置进程数与线程数，启用Keep-Alive与HTTP保持连接。
- 应用入口
  - callable为application，wsgi-file指向main.py，确保Flask应用可被uWSGI加载。

```mermaid
sequenceDiagram
participant Client as "客户端"
participant UWSGI as "uWSGI"
participant APP as "Flask 应用(application)"
participant MAIN as "main.py"
Client->>UWSGI : "HTTP 请求 0.0.0.0 : 5000"
UWSGI->>MAIN : "加载 wsgi-file"
MAIN-->>APP : "返回 application 对象"
UWSGI->>APP : "转发请求"
APP-->>UWSGI : "响应数据"
UWSGI-->>Client : "返回响应"
```

图表来源
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [main.py:10-17](file://main.py#L10-L17)

章节来源
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [main.py:10-17](file://main.py#L10-L17)

### Python依赖管理与版本控制
- 依赖清单
  - requirements/requirements.txt包含大量第三方库及其版本约束，确保镜像一致性。
- 安装顺序
  - 先安装核心依赖（Flask、uWSGI、numpy、tifffile），再安装完整依赖集合，降低首次启动失败概率。
- 版本来源
  - 通过阿里云/清华源加速下载，减少网络波动影响。

章节来源
- [requirements/requirements.txt:1-58](file://requirements/requirements.txt#L1-L58)
- [Dockerfile:43-48](file://Dockerfile#L43-L48)

### OpenSlide库安装与配置
- 安装步骤
  - 将openslide-so目录复制到/usr/lib，执行ldconfig刷新系统库缓存。
- 作用
  - 为WSI图像读取与处理提供底层支持，确保OpenSlide Python绑定可用。

章节来源
- [Dockerfile:16-17](file://Dockerfile#L16-L17)

### 环境变量与配置加载
- 环境变量
  - 通过ENV/PROFILE控制加载对应环境配置文件（如dev、prod）。
- 配置来源
  - initapp.py从configs目录按环境导入配置对象，并从Nacos拉取动态配置。
- 端口与服务
  - 环境配置中SERVER_PORT默认5000，uWSGI监听0.0.0.0:5000。

章节来源
- [initapp.py:34-54](file://initapp.py#L34-L54)
- [dev.py:8-11](file://configs/dev.py#L8-L11)
- [prod.py:8-11](file://configs/prod.py#L8-L11)

## 依赖关系分析
- 组件耦合
  - uWSGI依赖main.py导出的application对象；initapp.py负责配置加载与外部服务集成；环境配置文件决定运行参数。
- 外部依赖
  - MySQL、Redis、Nacos等外部服务需在容器外或通过编排平台提供。

```mermaid
graph LR
U["uwsgi.ini"] --> M["main.py"]
M --> I["initapp.py"]
I --> CDev["configs/dev.py"]
I --> CProd["configs/prod.py"]
I --> Ext["外部服务(MySQL/Redis/Nacos)"]
```

图表来源
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [main.py:10-17](file://main.py#L10-L17)
- [initapp.py:46-54](file://initapp.py#L46-L54)
- [dev.py:8-22](file://configs/dev.py#L8-L22)
- [prod.py:8-22](file://configs/prod.py#L8-L22)

章节来源
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [main.py:10-17](file://main.py#L10-L17)
- [initapp.py:46-54](file://initapp.py#L46-L54)
- [dev.py:8-22](file://configs/dev.py#L8-L22)
- [prod.py:8-22](file://configs/prod.py#L8-L22)

## 性能考虑
- 并发与线程
  - uWSGI配置了进程与线程数量，可根据CPU核数与内存资源调整，避免过度并发导致上下文切换开销。
- Keep-Alive
  - 启用HTTP Keep-Alive与连接头，减少握手开销，提升高并发场景下的吞吐量。
- 依赖安装优化
  - 先安装核心依赖，再安装完整依赖集合，缩短首次启动时间。
- 资源限制
  - 建议在容器编排层设置CPU与内存限制，防止突发流量导致资源争用。

## 故障排除指南
- OpenSlide库未识别
  - 确认openslide-so已复制到/usr/lib且执行ldconfig；重启容器后再次验证。
- 依赖安装失败
  - 检查网络与镜像源配置；确认requirements.txt版本约束与Python版本兼容。
- 端口冲突
  - uWSGI默认监听5000，若宿主机占用需调整映射端口或停止占用进程。
- 环境变量未生效
  - 确保ENV/PROFILE正确传递；检查configs目录是否存在对应配置文件。
- Nacos连接失败
  - 核对Nacos地址、命名空间、DATA_ID与GROUP配置；确认网络可达性。

章节来源
- [Dockerfile:16-17](file://Dockerfile#L16-L17)
- [Dockerfile:43-48](file://Dockerfile#L43-L48)
- [uwsgi.ini:1-16](file://uwsgi.ini#L1-L16)
- [dev.py:13-22](file://configs/dev.py#L13-L22)
- [prod.py:13-22](file://configs/prod.py#L13-L22)

## 结论
通过Dockerfile明确的构建流程、build_image.sh自动化构建与推送、uwsgi.ini规范化的运行时配置，以及initapp.py基于环境变量的灵活配置加载，PACMVS WSI系统实现了可复现、可扩展的容器化部署方案。结合合理的资源限制与健康检查策略，可在生产环境中稳定运行。

## 附录

### 容器部署命令示例与最佳实践
- 构建镜像
  - 使用build_image.sh自动完成登录、构建、推送与清理。
- 运行容器
  - 示例命令展示如何设置环境变量、端口映射与卷挂载，具体命令请参考项目README中的示例。
- 最佳实践
  - 将敏感配置置于外部密钥管理或环境注入；使用只读根文件系统与最小权限原则；开启健康检查与日志采集。

章节来源
- [build_image.sh:1-19](file://build_image.sh#L1-L19)
- [README.md:27-30](file://README.md#L27-L30)

### 健康检查与资源限制
- 健康检查
  - 建议在编排层对容器进行健康检查，探测端口与关键接口，确保服务可用。
- 资源限制
  - 在容器编排层设置CPU与内存上限，避免单容器占用过多资源影响集群稳定性。

### 常见问题与解决方案
- 依赖安装超时
  - 切换更稳定的镜像源或离线缓存依赖包。
- 端口被占用
  - 修改容器端口映射或释放宿主机端口。
- 配置不生效
  - 核对ENV/PROFILE与configs目录文件名是否一致。