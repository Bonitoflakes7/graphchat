from langchain_neo4j import Neo4jGraph, GraphCypherQAChain
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()

def get_env(key):
    try:
        return st.secrets[key]
    except:
        return os.getenv(key)

CYPHER_GENERATION_TEMPLATE = """You are an expert Neo4j Cypher query writer for ComixCanal, a comic book company.

Use the schema below to write Cypher queries. Important facts about the data:
- Publisher names are exactly: 'ComixCanal Press', 'DC Ink', 'Vertigo'
- Genre names are exactly: 'Superhero', 'Horror', 'Mystery', 'Fantasy', 'Slice of Life'
- Authors at ComixCanal Press are: Priya Rao, Ravi Menon, Sara Okafor
- Always use CONTAINS or toLower() for partial name matches
- For "top authors" queries, rank by number of comics written

Schema:
{schema}

Question: {question}
Cypher query:"""

CYPHER_GENERATION_PROMPT = PromptTemplate(
    input_variables=["schema", "question"],
    template=CYPHER_GENERATION_TEMPLATE,
)

def load_graph():
    graph = Neo4jGraph(
        url=get_env("NEO4J_URI"),
        username=get_env("NEO4J_USERNAME"),
        password=get_env("NEO4J_PASSWORD"),
        database=get_env("NEO4J_DATABASE"),
    )
    graph.refresh_schema()
    return graph

def load_chain(graph):
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=get_env("GROQ_API_KEY"),
        temperature=0,
    )

    chain = GraphCypherQAChain.from_llm(
        llm=llm,
        graph=graph,
        verbose=True,
        allow_dangerous_requests=True,
        cypher_prompt=CYPHER_GENERATION_PROMPT,
    )
    return chain