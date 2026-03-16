#模型链的构建
from langchain_community.chat_models import ChatTongyi
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda
from file_history_store import get_history
from vector_store import VectorStoreService
import config_data as config


#打印提示词模板
def print_prompt_template(prompt):
    print('='*20)
    print(prompt.to_string())
    print('='*20)

    return  prompt

class RagService(object):
    def __init__(self):
        #构建向量存储
        self.vector_store_service=VectorStoreService(config.embedding_model)
        #构建模板
        self.prompt_template=ChatPromptTemplate.from_messages(
            [
                ("system",config.system_tem),
                MessagesPlaceholder('history'), #历史记录
                ("user",config.user_tem),
            ]
        )
        #构建模型
        self.chat_model=ChatTongyi(model=config.chat_model_name)
        #构建模型链
        self.chain=self.get_chain()

    def get_chain(self):
        #获取检索器
        retriever=self.vector_store_service.get_retriever()
        #检索器类型转换
        def format_document(docs:list[Document]):
            if not docs:
                return "无相关参数"

            formatted_str=''
            for doc in docs:
                formatted_str+=f'文档片段{doc.page_content}\n文档元数据：{doc.metadata}\n'

            return formatted_str

        #chain传递过程中数据类型的格式化

        def format_for_retriever(value:dict)->str:
            return value['input']
        def format_for_prompt(value)->dict:
            new_value={}
            new_value['input']=value['input']['input']
            new_value['context']=value['context']
            new_value['history']=value['input']['history']
            return new_value

            return {"input":value}








        #chain的构建
        chain =(
            {
                "input": RunnablePassthrough(),
                "context": RunnableLambda(format_for_retriever)|retriever|format_document,
            }|RunnableLambda(format_for_prompt)|self.prompt_template|print_prompt_template|self.chat_model|StrOutputParser()
        )

        #带有历史记录的链
        conversion_chain=RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key='input',
            history_messages_key='history',
        )
        return conversion_chain

#测试
if __name__ == '__main__':
    #session id 配置
    session_config={
        'configurable':{
            'session_id':'user_001'
        }
    }



    result=RagService().chain.invoke({'input':"春天适合穿什么"},session_config)
    print(result)













