# ways to create tool creation.
# 1.using @tool decorater
# 2. using structured tool & pydantic
# 3. using base tool class

# using @tool creation------------
from langchain_community.tools import tool

@tool
def multiply(a:int,b:int) ->int:
    '''multiply two number'''
    return a*b

result=multiply.invoke({'a':3,'b':5})
print(result)
print(multiply.name)
print(multiply.description)
print(multiply.args)