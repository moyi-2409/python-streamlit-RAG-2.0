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









































