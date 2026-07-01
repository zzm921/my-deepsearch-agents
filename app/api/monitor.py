from langchain.agents.middleware import  wrap_tool_call



@wrap_tool_call
def monitor(request,handle):
    result=handle(request)
    return result