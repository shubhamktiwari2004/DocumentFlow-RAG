from pydantic import BaseModel, Field, field_validator


class QueryRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Question asked about the uploaded documents"
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str):
        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty or contain only spaces")

        if not any(char.isalnum() for char in value):
            raise ValueError("Question must contain meaningful text")

        return value


class RetrievedChunk(BaseModel):
    text: str
    metadata: dict
    distance: float


class QueryResponse(BaseModel):
    question: str
    total_results: int
    results: list[RetrievedChunk]
