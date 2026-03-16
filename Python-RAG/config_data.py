#配置属性库



#md5文件夹路径
md5_path ='./md5.txt'

#chroma
collection_name='rag'
embedding_model='text-embedding-v4'
persist_directory='./chroma_db'

#spliter
chunk_size=1000
chunk_overlap=100
separators=('\n\n','\n','.','!','?','。','！','？',' ','')

max_split_char_number=1000  #文本分割器中的阈值

#向量检索器返回的文本数量
similarity_threshold=1

#聊天模型
chat_model_name='qwen3-max'

#聊天模板参数
system_tem='以我提供的参考资料为主，简洁专业回答问题，参考资料：{context}。并且我提供用户的历史对话记录，如下'
user_tem='用户提问：{input}'

#session_id
session_config={
        'configurable':{
            'session_id':'user_001'
        }
    }

