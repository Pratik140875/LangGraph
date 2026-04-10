from pydantic import BaseModel, Field
from typing import List

class Reflection(BaseModel):
    missing: str = Field(description="Critiquewhat is missing")
    superfluous: str = Field(description="Critique what is superfluous or unnecessary")
    inaccurate: str = Field(description="Critique what is inaccurate or wrong")

class AnswerQuestion(BaseModel):
    "Answer the question based on the provided information"

    answer: str = Field(description="~250 words detailed answer to the question")
    search_queries: List[str] = Field(description="1-3 search queries for researching improvements to address the critique of current answer")
    reflection: Reflection = Field(description="Reflection on the initial answer, including critique and recommendations for improvement")

class ReviseAnswer(AnswerQuestion):
    "Revise the answer to the question based on the reflection and research findings"

    references: List[str] = Field(description="List of references used to improve the answer, including URLs and citations")