from langchain.tools import tool

@tool
def get_table_data(file):
    """
    读取表结构和部分数据预览，帮助模型理解表里有什么
    :param file:
    :return:
    """

    return ""