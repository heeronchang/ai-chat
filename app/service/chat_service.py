import json
from typing import List
from app.llm.deepseek_client import call_llm_deepseek_stream
from app.schema.request import GenerateRequest


async def chat_stream(reqs: List[GenerateRequest], request_id: str):
    async for resp in call_llm_deepseek_stream(reqs, request_id):
        yield f"data: {json.dumps(resp.model_dump(), ensure_ascii=False)}\n\n"
    yield "data: [DONE]\n\n"
