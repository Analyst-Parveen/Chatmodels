from langchain_community.tools import StructuredTool
from pydantic import BaseModel,Field

class multiplyinput(BaseModel):
    a:int=Field(..., description='the first number to add')
    b:int=Field(...,description='the second number to add')

def multiply_fun(a:int,b:int)->int:
    return a*b

multiply_tool=StructuredTool.from_function(
    func=multiply_fun,
    name='multiply',
    description='multiply two number',
    args_schema=multiplyinput
)    
result =multiply_tool.invoke({'a':11,'b':11})
print(result)
print(multiply_tool.name)
print(multiply_tool.description)
print(multiply_tool.args)