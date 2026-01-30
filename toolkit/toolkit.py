from langchain_community.tools import tool
#------------------
@tool
def add(a:int,b:int)->int:
    '''add to numbers'''
    return a+b

# -------------------------------------
@tool
def multiply(a:int,b:int)->int:
    '''multiply two numbers'''
    return a*b

class mathtoolkit:
    def get_tools(self):
        return [add,multiply]
    
toolkit=mathtoolkit()
tools=toolkit.get_tools() 
# print(tools)   

for tool in tools:
    print(tool.name,'=>',tool.description)