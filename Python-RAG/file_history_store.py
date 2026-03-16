import os,json
from typing import Sequence


from langchain_core.messages import  messages_to_dict, BaseMessage, messages_from_dict
from langchain_core.chat_history import BaseChatMessageHistory


def get_history(session_id):
    return FileChatMessageHistory(session_id,'./chat_history')

class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self,session_id,storage_path):
        self.session_id=session_id
        self.storage_path=storage_path
        #获取完整的文件路径
        self.file_path=os.path.join(self.storage_path,self.session_id)

        os.makedirs(os.path.dirname(self.file_path),exist_ok=True)

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:

        all_messages = list(self.messages) + list(messages)
        # 正确序列化整个消息列表
        new_messages = messages_to_dict(all_messages)
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(new_messages, f)

    @property
    def messages(self)->list[BaseMessage]:
        try:
            with open(self.file_path,'r',encoding='utf-8') as f:
                messages_data=json.load(f)
                return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []

    def clear(self)->None:
        with open(self.file_path,'w',encoding='utf-8') as f:
            json.dump([],f)