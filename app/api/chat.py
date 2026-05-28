from typing import List
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.schema.request import ChatRequest
from app.service.chat_service import chat_stream
from app.utils.request_trace_id import request_id

router = APIRouter()


@router.post("/chat")
async def chat(
    reqs: List[ChatRequest],
):
    chat_request_id = request_id()
    return StreamingResponse(
        chat_stream(reqs, chat_request_id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",  # 禁用 nginx 缓冲
            "Content-Type": "text/event-stream"
        }
    )
