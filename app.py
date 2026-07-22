from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#creating my prompt
prompt = ChatPromptTemplate.from_messages(
   [
       ("system",'you are helpfull assistant. please respond to the question asked.'),
       ("user","Question:{question}")

   ]
     
)

#streamlit code
st.title("welcome to sujal's Ai")
st.title("where should we begin!")
input_text = st.text_input("What question do you have")
 
#now we are using LLM model (gemma2)
llm =Ollama(model="gemma2:2b")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

#validation based input
if input_text:
    st.write(chain.invoke({"question":input_text}))
