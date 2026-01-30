from langchain_community.tools import DuckDuckGoSearchRun,ShellTool

search_tool=DuckDuckGoSearchRun()
Result=search_tool.invoke('who is the current captain of india cricket team and hockey team ')
# print(Result)

# shelltool -----------------------------------------------
shell_tool=ShellTool()
Result1=shell_tool.invoke('whoami')
print(Result1)