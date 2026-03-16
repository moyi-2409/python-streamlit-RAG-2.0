#将传入的文件转化为知识库，并保存



import os

import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import  datetime



#定义工具函数，对mad5进行处理
#检查md5
def check_md5(md5_str: str)->bool:
    #先判断config_data中有没有文件
    if not os.path.exists(config.md5_path):
        #创建一个新的文件并关闭
        open(config.md5_path, 'w',encoding='utf-8').close()
        return False
    else:
        # md5_str与config_data比较
        for line in open(config.md5_path, 'r',encoding='utf-8').readlines():
            if md5_str == line.strip():
                return True
        return False

#保存md5
def save_md5(md5_str: str):
    with open(config.md5_path, 'a',encoding='utf-8') as f:
        f.write(md5_str+'\n')

#将输入字符串转化为md5字符串
def get_string_md5(input_str: str)->str:
    #将字符串转化为bytes字节数组
    str_bytes = input_str.encode(encoding='utf-8')
    #创建md5对象
    md5_obj = hashlib.md5()
    md5_obj.update(str_bytes)
    md5_hex= md5_obj.hexdigest()

    return md5_hex


#将传入的文件进行处理
class KnowledgeBaseService(object):
    def __init__(self):
        #向量存储库Chroma
        self.chroma=Chroma(
            collection_name=config.collection_name, #数据库表名
            embedding_function=DashScopeEmbeddings(model=config.embedding_model),   #检索模型
            persist_directory=config.persist_directory, #数据库本地存储文件夹
        )
        #文本分割器
        self.spliter=RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,   #分割后的文本最大长度
            chunk_overlap=config.chunk_overlap, #连续文本段之前的字符重叠数量
            separators=config.separators,   #自然段落划分的符号
            length_function=len, #统计长度

        )



    def upload_by_str(self,data,filename):
        #将存入的文件向量化，存入向量数据库中

        #将字符串转化为md5
        md5_hex=get_string_md5(data)

        #检查文件是否存在
        if check_md5(md5_hex):
            return '文件已存在'

        #文本分割器
        if len(data)>config.max_split_char_number:
            knowledge_chunks:list[str]=self.spliter.split_text(data)
        else:
            knowledge_chunks=[data]

        metadata={
            'source': filename,
            'create_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'operator': '小旺'
        }
        self.chroma.add_texts(
            texts=knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks],
        )
        #本地保存
        save_md5(md5_hex)

        return '[成功]成功载入向量库'


if __name__ == '__main__':
    kb=KnowledgeBaseService()
    print(kb.upload_by_str('邹佳旺','textfile'))








