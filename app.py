from flask import Flask,render_template,jsonify,request
from src.helper import download_hugging_face_embeddings
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain_pinecone import Pinecone as LangPinecone
from pinecone import Pinecone
from dotenv import load_dotenv
from src.prompt import *
import os


app=Flask(__name__)
load_dotenv()

api_key = os.environ.get("GROQ_API_KEY")

PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY")
INDEX_NAME = "chat-bot"

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(INDEX_NAME)

embedding=download_hugging_face_embeddings()
docsearch=LangPinecone.from_existing_index(INDEX_NAME,embedding)#for loading all embeddings already stored in pinecone

prompt=PromptTemplate(input_variables=["context","question"],template=template)
chain_type_kwargs={"prompt":prompt}

llm = ChatGroq(
    api_key=api_key,
    model="llama-3.1-8b-instant",
    temperature=0.7,
    max_tokens=512
)
qa = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=docsearch.as_retriever(search_kwargs={"k": 2}),
    return_source_documents=True,
    chain_type_kwargs=chain_type_kwargs
)

@app.route("/")#if the request for the app is asked this will go to chat.html
def index():
    return render_template('chat.html')
@app.route("/get",methods=["GET","POST"])
def chat():
    msg=request.form['msg']
    input=msg
    print(input)
    result=qa({"query":input})
    print("Response :",result['result'])
    return str(result['result'])

if __name__=='__main__':
    app.run(debug=True)




