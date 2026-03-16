#向量存储
from re import search

from langchain_chroma import Chroma
import config_data as config
from langchain_community.embeddings import DashScopeEmbeddings


#创建类
class VectorStoreService(object):
    def __init__(self,embedding:str):
        self.embedding=DashScopeEmbeddings(model=embedding)
        self.vector_store=Chroma(
            collection_name=config.collection_name, #数据库表名
            embedding_function=self.embedding,   #检索模型
            persist_directory=config.persist_directory, #数据库本地存储文件夹
        )

    def get_retriever(self):
        #向量检索器
        return self.vector_store.as_retriever(search_kwargs={'k':config.similarity_threshold})

#测试
if __name__ == '__main__':
    retriever=VectorStoreService(config.embedding_model).get_retriever()
    res=retriever.invoke('男，180cm，尺码推荐')
    print(res)

















