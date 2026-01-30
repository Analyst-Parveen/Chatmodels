from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from   langchain_community.vectorstores import FAISS,Chroma
from langchain_core.prompts import PromptTemplate
from models import embedding,llms

path = "C:/Users/PC-032/Desktop/youtbe_chatbot_project/machine_learning.pdf"

reader = PyPDFLoader(path)
docs = reader.load()

text = " ".join(chunk.page_content for chunk in docs)

# splitting
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=10)
chunks = splitter.create_documents([text])

# vector storing ----------
vector_store=Chroma.from_documents(chunks,embedding)

vector_store.persist()
print("Chroma vector store created and saved successfully")

# Retrieval method
retriever=vector_store.as_retriever(search_type='similarity',search_kwargs={'k':8})


# Augmentation ---------------------------------------------------------------
prompt=PromptTemplate(
    template='''you aree a helpful assistant.
    answer only from the provided transcript context.
    if he content is insufficient,just say you don't know  content : {content}. and question : {question}.''',
    input_variables=['content','question']
)

question='what are the types of supervised machine learning'

retrieved_documents=retriever.invoke(question)
content_text='\n\n'.join( doc.page_content for doc in retrieved_documents)

final_prompt=prompt.invoke({
    'content':content_text,
    'question':question
})


# generation ---------steps ---------------
answer=llms.invoke(final_prompt)
print(answer.content)

