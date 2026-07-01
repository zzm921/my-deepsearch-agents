from deepagents import  create_deep_agent
from langgraph.checkpoint.memory import  InMemorySaver
from langchain.agents.middleware import ModelCallLimitMiddleware
from langchain.tools import tool
from app.agent.llm import llm

checkpoint=InMemorySaver()
thread_config={"configurable":{"thread_id":'erdaye'}}
@tool
def delete_database(table_name: str):
    """
    删除数据库表

    这是高风险动作，所以会在 interrupt_on 中配置为执行前中断
    示例只返回模拟结果，不会真的删除数据库表
    """
    print(f"调用 delete_database 工具，准备删除 {table_name} 表")
    return f"已删除表：{table_name}"


@tool
def delete_file(file_name: str):
    """
    删除文件

    这是高风险动作，所以会在 interrupt_on 中配置为执行前中断
    示例只返回模拟结果，不会真的删除本地文件
    """
    print(f"调用 delete_file 工具，准备删除 {file_name} 文件")
    return f"已删除文件：{file_name}"


@tool
def select_database(table_name: str):
    """
    查询数据库表数据

    查询动作属于低风险读操作，本示例不会对它做人工审批
    """
    print(f"调用 select_database 工具，查询 {table_name} 表数据")
    return f"已查询表 {table_name} 的数据"


main_agent=create_deep_agent(
    model=llm,
    checkpointer=checkpoint,
    tools=[delete_database, delete_file, select_database],
    system_prompt="回答使用中文，调用对应的工具实现对应的功能！",
    middleware=[
        ModelCallLimitMiddleware(
            thread_limit=2,
            run_limit=2,
            exit_behavior='error'
        ),
    ],
    interrupt_on={ "delete_database": False,
        "delete_file": False,
        "select_database": False,}


)


result = main_agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "先查询product表的数据！再删除user表，最后，删除zhaoweifeng.txt文件",
            }
        ]
    },
    config=thread_config,
)

print(f"最终结果{result['messages'][-1].content}")