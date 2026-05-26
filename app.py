



###########################################
# Basic Rag
###########################################

# import warnings
# warnings.filterwarnings("ignore")

# from dotenv import load_dotenv
# import os
# import streamlit as st
# from PyPDF2 import PdfReader

# from langchain_openai import ChatOpenAI
# from langchain_openai import OpenAIEmbeddings

# from langchain_community.vectorstores import FAISS
# from langchain.chains import ConversationalRetrievalChain

# from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter

# # Load env variables
# load_dotenv()

# # OpenAI Key
# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")


# # PDF Loader
# def load_pdf(file):
#     reader = PdfReader(file)
#     text = ""

#     for page in reader.pages:
#         extracted = page.extract_text()

#         if extracted:
#             text += extracted

#     return text


# # Streamlit UI
# st.title("First PDF Chat App")

# uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

# if uploaded_file:

#     with st.spinner("Reading PDF..."):

#         pdf_text = load_pdf(uploaded_file)

#         # Split text
#         text_splitter = RecursiveCharacterTextSplitter(
#             chunk_size=300,
#             chunk_overlap=30
#         )

#         chunks = text_splitter.split_text(pdf_text)

#         # Embeddings
#         embeddings = OpenAIEmbeddings()

#         # Vector DB
#         docsearch = FAISS.from_texts(chunks, embeddings)

#         # LLM
#         llm = ChatOpenAI(
#             model="gpt-4o-mini",
#             temperature=0
#         )

#         # QA Chain
#         # qa_chain = ConversationalRetrievalChain.from_llm(
#         #     llm=llm,
#         #     retriever=docsearch.as_retriever()
#         # )
#         retriever = docsearch.as_retriever(
#             search_type="similarity",
#             search_kwargs={"k": 3}
#         )
#         qa_chain = ConversationalRetrievalChain.from_llm(
#             llm=llm,
#             retriever=retriever
#         )
        

#     st.success("PDF loaded successfully!")

#     # Chat History
#     if "chat_history" not in st.session_state:
#         st.session_state.chat_history = []

#     # User Question
#     question = st.text_input("Ask a question about the PDF")

#     if question:

#         result = qa_chain.invoke({
#             "question": question,
#             "chat_history": st.session_state.chat_history
#         })

#         answer = result["answer"]

#         st.session_state.chat_history.append(
#             (question, answer)
#         )
#         st.session_state.chat_history = st.session_state.chat_history[-5:]

#         st.write("### Answer")
#         st.write(answer)




#################################################
#               End
#################################################














###########################################
# Agentic Rag
###########################################

import warnings
warnings.filterwarnings("ignore")

from dotenv import load_dotenv
import os
import streamlit as st

from PyPDF2 import PdfReader

from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings

from langchain_community.vectorstores import FAISS

from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain.memory import ConversationBufferMemory

from langchain.tools import Tool

from langchain.agents import initialize_agent
from langchain.agents import AgentType

# Load env
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

# PDF Loader
def load_pdf(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text

# UI
st.title("Agentic PDF RAG")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type="pdf"
)

if uploaded_file:

    with st.spinner("Processing PDF..."):

        pdf_text = load_pdf(uploaded_file)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_text(pdf_text)

        embeddings = OpenAIEmbeddings()

        vectorstore = FAISS.from_texts(
            chunks,
            embeddings
        )

        retriever = vectorstore.as_retriever(
            search_kwargs={"k": 3}
        )

        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

        # Memory
        memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

        # Retriever Tool
        retriever_tool = Tool(
            name="PDF Search",
            func=lambda q: "\n".join(
                [
                    doc.page_content
                    for doc in retriever.get_relevant_documents(q)
                ]
            ),
            description="Useful for answering questions from PDF"
        )

        # Agent
        agent = initialize_agent(
            tools=[retriever_tool],
            llm=llm,
            agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
            memory=memory,
            verbose=True
        )

    st.success("Agent Ready!")

    question = st.text_input(
        "Ask anything about PDF"
    )

    if question:

        response = agent.invoke(question)

        st.write("### Answer")

        st.write(response["output"])


#################################################
#               End
#################################################
