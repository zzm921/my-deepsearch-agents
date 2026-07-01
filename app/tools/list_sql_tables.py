from langchain.tools import tool

@tool
def list_sql_tables(file):
    """
    列出数据库中的可用表
    :param file:
    :return:
    """

    return ""