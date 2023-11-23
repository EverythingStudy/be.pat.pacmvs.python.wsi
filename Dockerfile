#基础镜像
FROM python:3.9
# 创建目录
RUN mkdir -p /staitech-openslide-python



COPY . staitech-openslide-python
WORKDIR staitech-openslide-python

#WORKDIR /staitech-openslide-python

# 挂载目录
#VOLUME /staitech-openslide-python

COPY ./openslide-so /usr/lib
CMD ldconfig

#COPY ./requirements /staitech-openslide-python
#COPY ./common /staitech-openslide-python
#COPY ./configs /staitech-openslide-python
#COPY ./models /staitech-openslide-python
#COPY ./logic /staitech-openslide-python
#COPY ./tests /staitech-openslide-python
#COPY ./Dockerfile /staitech-openslide-python
#COPY ./handlers /staitech-openslide-python
#COPY ./initapp.py /staitech-openslide-python
#COPY ./main.py /staitech-openslide-python
#COPY ./README.md /staitech-openslide-python





#定义时区参数
#ENV TZ=Asia/Shanghai

#设置时区
#RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo '$TZ' > /etc/timezone

# 在镜像容器中执行命令
#RUN pip install Flask && pip install uwsgi -i https://pypi.tuna.tsinghua.edu.cn/simple/
COPY requirements/requirements.txt  /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt -i https://mirrors.aliyun.com/pypi/simple
RUN pip install Flask -i https://pypi.tuna.tsinghua.edu.cn/simple
RUN pip install uwsgi -i https://mirrors.aliyun.com/pypi/simple
RUN pip install numpy -i https://pypi.tuna.tsinghua.edu.cn/simple
RUN pip install tifffile -i https://pypi.tuna.tsinghua.edu.cn/simple



#RUN pip install -r requirements/requirements.txt -i https://mirrors.aliyun.com/pypi/simple

#CMD ["/usr/local/bin/uwsgi", "--http", ":5000", "--wsgi-file", "main.py", "--processes", "4"]
#CMD ["python", "main.py","runserver","0.0.0.0:5000"]
# 容器启动时执行指令,每个Dockerfile只能有一条CMD命令
CMD ["uwsgi","--ini","uwsgi.ini"]

