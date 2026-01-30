from langchain.tools import BaseTool
from pydantic import BaseModel,Field
from typing import Type

class multiplyinput(BaseModel):
    a:int=Field(..., description='the first number to add')
    b:int=Field(...,description='the second number to add')

class multiplytool(BaseTool):
    name:str='multiply'
    description:str='multiply two numbers'
    args_schema:Type[BaseModel]=multiplyinput
    def _run(self,a:int,b:int)->int:
        return a*b
multiply_tool=multiplytool()
result =multiply_tool.invoke({'a':11,'b':11})
print(result)
print(multiply_tool.name)
print(multiply_tool.description)
print(multiply_tool.args)