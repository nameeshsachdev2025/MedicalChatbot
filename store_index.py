from src.helper import load_pdf,text_split,download_hugging_face_embeddings
from langchain_pinecone import Pinecone as LangPinecone
from pinecone import Pinecone
from dotenv import load_dotenv
import os

load_dotenv()
PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY")
INDEX_NAME = "chat-bot"

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(INDEX_NAME)

extracted_data = load_pdf("data/")
text_chunks = text_split(extracted_data)
print("Total chunks:", len(text_chunks))

embedding=download_hugging_face_embeddings()

docsearch=docsearch=LangPinecone.from_texts([t.page_content for t in text_chunks],embedding=embedding,index_name=INDEX_NAME)


