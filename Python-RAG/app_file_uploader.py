"""
基于streamlit，完成文件的上传，对知识库进行更新
"""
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
