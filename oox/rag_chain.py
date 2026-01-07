from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from .llm import llm

template = """
Sei un assistente utile.
Usa solo il contesto fornito.
Rispondi sempre in ITALIANO.

CONTESTO:
{context}

DOMANDA:
{question}

RISPOSTA:
"""

prompt = ChatPromptTemplate.from_template(template)

def build_rag_chain(retriever):
    return (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
