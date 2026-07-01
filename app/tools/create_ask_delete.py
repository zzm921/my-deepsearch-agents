from langchain.tools import tool

@tool
def create_ask_delete(file):
    """
    创建会话、向知识库提问，并在完成后清理会话
    :param file:
    :return:
    """

    return ""