"""
基于内存缓存
使用 memory_cache 实例即可
参考：https://blog.csdn.net/hsunnyc/article/details/123590954
"""
class FileMemoryCache:

    def __init__(self):
        self.__cache = {}

    def set_value(self, k, v):
        """
        将值放入缓存中

        :param k: 缓存的 key
        :param v: 缓存值
        """
        value = v
        self.__cache[k] = value

    def get_value(self, k):
        """
        通过缓存key获取值

        :param k: key
        :return: value
        """
        if self.__cache[k]:
            return self.__cache[k]
        return None


    def get_list(self):
        """
        返回列表
        """
        return self.__cache


FILE_MEMORY_CACHE = FileMemoryCache()

