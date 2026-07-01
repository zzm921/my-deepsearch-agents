from langchain.agents.middleware import wrap_tool_call
from langchain.tools import tool
from deepagents import create_deep_agent

from app.agent.llm import llm
from langgraph.checkpoint.memory import InMemorySaver

@tool
def add_number(a,b):
    """
    加法
    :param a:
    :param b:
    :return:
    """
    return a+b

@wrap_tool_call
def log_tool_call(request,handler):
    """
       工具调用中间件：在目标工具执行前后打印调用信息
       """
    print("--------进入了工具中间件----------")
    print(f"request : {request}")  # 本次工具调用请求，包含工具名、工具参数等信息
    print(f"handler : {handler}")  # 真正执行目标工具的调用器
    result =handler(request)
    # 后置增强：这里可以包装返回结果、做敏感信息过滤，或者记录工具耗时
    print("--------退出工具中间件----------")
    print(f"result:{result}")

    return result

@wrap_tool_call
def monitor_tool(request,handler):
    tool_name=request.tool_call['name']
    tool_args=request.tool_call['args']

    print(f"准备调用工具: {tool_name}")
    print(f"工具参数: {tool_args}")

    result = handler(request)

    print(f"工具调用完成: {tool_name}")
    return result

checkpoint=InMemorySaver()
main_agent=create_deep_agent(
    model=llm,
    checkpointer=checkpoint,
    tools=[add_number],
    middleware=[log_tool_call,monitor_tool],
    system_prompt="你是一个计算器助手，使用add_numbers工具完成加法计算，回答仅返回计算结果。",

)
thread_config = {"configurable": {"thread_id": "middleware_test_1"}}

result = main_agent.invoke(
    {"messages": [{"role": "user", "content": "帮我计算 100 + 200 的结果"}]},
    config=thread_config,
)

print("\n=== 最终回复 ===")
print(result["messages"][-1].content)