from typing import List
from pydantic import BaseModel
from langchain_classic.schema import Document


class RagState(BaseModel):
    """State object for RAG workflow"""

    question: str
    retrieved_docs: List[Document] = []
    answer: str = ""
