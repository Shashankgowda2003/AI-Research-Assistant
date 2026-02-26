from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
from typing import List
import arxiv
import requests
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
import spacy
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import StrOutputParser
import os
from dotenv import load_dotenv

load_dotenv()

# Download the spacy model if you haven't already
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spacy model...")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

app = FastAPI()

# Initialize the language model
llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class QueryRequest(BaseModel):
    topic: str

class ResearchResult(BaseModel):
    title: str
    url: str
    summary: str

class BlogPost(BaseModel):
    title: str
    content: str

@app.post("/research", response_model=List[ResearchResult])
def research_agent(request: QueryRequest):
    try:
        search = arxiv.Search(
            query=request.topic,
            max_results=5,
            sort_by=arxiv.SortCriterion.Relevance
        )
        results = []
        for result in search.results():
            results.append(
                ResearchResult(
                    title=result.title,
                    url=result.pdf_url,
                    summary=result.summary
                )
            )
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/summarize", response_model=str)
def summarizer_agent(results: List[ResearchResult]):
    try:
        text_to_summarize = " ".join([res.summary for res in results])
        parser = PlaintextParser.from_string(text_to_summarize, Tokenizer("english"))
        summarizer = LsaSummarizer()
        summary = summarizer(parser.document, 2)  # Summarize to 2 sentences
        return " ".join([str(sentence) for sentence in summary])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/write", response_model=BlogPost)
def writer_agent(summary: str):
    try:
        prompt = ChatPromptTemplate.from_template(
            "You are a talented blog writer. Based on the following summary, write an engaging and simplified blog post for a general audience. The blog post should have a title and content. Return the response as a JSON object with 'title' and 'content' keys. Summary: {summary}"
        )
        chain = prompt | llm | StrOutputParser()
        response = chain.invoke({"summary": summary})
        
        # The response from the LLM is a string, we need to parse it as JSON
        # This is a simplification. A more robust solution would handle potential JSON parsing errors.
        import json
        blog_post_data = json.loads(response)

        return BlogPost(title=blog_post_data['title'], content=blog_post_data['content'])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
