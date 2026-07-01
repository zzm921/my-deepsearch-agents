from langchain.tools import tool


@tool
def generate_markdown(query:str)->str:
    """
    把最终结果写成markdown标准
    :param query: 输入
    :return: 转换成markdown后的结果
    """
    markdown=""

    return markdown