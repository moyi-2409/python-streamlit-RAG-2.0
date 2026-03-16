#目标：1.文件上传以更新知识库2.RAG向量检索ai对话

#1.文件上传，更新知识库
import time

import streamlit as st

from konwledge_base import KnowledgeBaseService

#添加网页标题
st.title('更新知识库')

#文件上传
uploader_file=st.file_uploader(
    label='请上传文件',
    type='txt',
    accept_multiple_files=False,
)

if 'service' not in st.session_state:
    st.session_state['service']=KnowledgeBaseService()



#对文件进行处理
if uploader_file is not None:
    file_name=uploader_file.name
    file_type=uploader_file.type
    file_size=uploader_file.size/1024

    st.subheader(f'文件名：{file_name}')
    st.write(f'格式：{file_type}|大小：{file_size:.2f} KB')

    text=uploader_file.getvalue().decode('utf-8')   #获取文件内容,接收TXT文件

    with st.spinner('正在处理文件...'):
        time.sleep(1)
        result=st.session_state['service'].upload_by_str(text,file_name)
        st.write(result)





#2.RAG向量检索ai对话
import config_data as config
import streamlit as st

from rag import RagService

#标题
st.title(' rag 模型测试')
st.divider()

#将历史信息与rag进行保存
if 'message' not in st.session_state:
    st.session_state['message'] = [{'role': 'assistant', 'content': '你好，有什么可以帮助你？'}]
if 'rag' not in st.session_state:
    st.session_state['rag']=RagService()
#循环遍历出历史信息
for message in st.session_state['message']:
    st.chat_message(message['role']).write(message['content'])

#用户输入框
prompt=st.chat_input()
if prompt:
    #在页面构建用户的提问
    st.chat_message('user').write(prompt)
    st.session_state['message'].append({'role':'user','content':prompt})

    #构建流式输出
    ai_res_list =[]
    with st.spinner('正在思考中...'):
        res_stream=st.session_state['rag'].chain.stream({'input':prompt},config.session_config)

        #构建一个迭代器，将结果保存在列表中，并返回迭代器

        def capture(generator,cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message('assistant').write_stream(capture(res_stream,ai_res_list))
        st.session_state['message'].append({'role':'assistant','content':''.join(ai_res_list)})


