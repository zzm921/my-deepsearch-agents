from deepagents import create_deep_agent
from langchain.tools import  tool
from langgraph.checkpoint.memory import  InMemorySaver

from app.agent.llm import llm
from langgraph.types import  Command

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


checkpoint=InMemorySaver()

thread_config={
    "configurable":{
        "thread_id":"hitl-approval-demo"
    }
}

main_agent=create_deep_agent(
    model=llm,
    tools=[select_database, delete_database, delete_file],
    system_prompt="""
    """,
    subagents=[],
    checkpointer=checkpoint,
    interrupt_on={
        'select_database':False,
        'delete_database':True,
        'delete_file':True,
    }

)

result_1=main_agent.invoke(
    input={"messages":[
        {
            "role": "user",
            "content": "先查询 product 表的数据，再删除 user 表，最后删除 zhaoweifeng.txt 文件",
        }
    ]},
    config=thread_config
)

interrupts = result_1.get("__interrupt__", [])

if interrupts:
    action_requests = interrupts[0].value["action_requests"]
    print(
        "本次需要审核的工具数量："
        f"{len(action_requests)}，具体拦截的工具："
        f"{[action['name'] for action in action_requests]}"
    )
    decisions = []


    for action in action_requests:
        action_name = action["name"]

        # edit 表示人工不拒绝这个工具调用，但要先修正工具名或参数
        # edited_action 中的 name 是最终要执行的工具名，args 是修正后的工具参数
        if action_name == "delete_database":
            decisions.append(
                {
                    "type": "edit",
                    "edited_action": {
                        "name": action_name,
                        "args": {
                            "table_name": "archived_user",
                        },
                    },
                }
            )
        elif action_name == "delete_file":
            decisions.append({"type": "approve"})

    # 第二次 invoke 不再传用户原始问题，而是传 Command(resume=...)
    # config 必须继续使用第一次相同的 thread_id，Agent 才能找到之前暂停的位置
    result_2 = main_agent.invoke(
        Command(
            resume={
                "decisions": decisions,
            }
        ),
        config=thread_config,
    )

