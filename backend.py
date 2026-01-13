import os 
import pandas as pd 
from euriai.langgraph import EuriaiLangGraph

EURI_API_KEY = "euri-40cd4e1e03173f2476f1c1c599cf51269d8616cac8d304793ca50a2fbffd0b83"

graph = EuriaiLangGraph(
    api_key = EURI_API_KEY,
    default_model = "gpt-4.1-nano"
)

def ingest_csv(file_path):
    df = pd.read_csv(file_path)
    return df

def crawl_website(url):
    import requests
    from bs4 import BeautifulSoup
    response = requests.get(url)
    soup = BeautifulSoup(response.text , 'html.parser')
    text = ' '.join([p.get_text() for p in soup.find_all('p')])
    return text

def index_data(data):
    if 'processor' not in graph.graph.nodes:
        graph.add_ai_node(
            "processor",
            "process and enhance this text: {input}"
        )
        graph.set_entry_point("processor")
        graph.set_finish_point("processor")
    result = graph.run({"input": data})
    return result