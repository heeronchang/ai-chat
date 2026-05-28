import os
import logging
from typing import List
from dotenv import load_dotenv
from openai import OpenAI
from app.schema.response import ChatResponse
from app.schema.request import ChatRequest

load_dotenv()

MODEL = os.environ.get("DEEPSEEK_MODEL")
API_KEY = os.environ.get("DEEPSEEK_SILICONFLOW_API_KEY")
BASE_URL = os.environ.get("DEEPSEEK_BASE_URL")


def get_openai_client():
    if not API_KEY:
        logging.warning(
            "DEEPSEEK_SILICONFLOW_API_KEY is not set. LLM calls will fail."
        )
    return OpenAI(
        api_key=API_KEY or "missing-key",
        base_url=BASE_URL
    )


async def call_llm_deepseek_stream(
    messages: List[ChatRequest],
    request_id: str
):
    logging.info(f"MODEL={MODEL}")
    client = get_openai_client()
    try:
        logging.info(f"[LLM][{request_id}]")

        response = client.chat.completions.create(
            model=MODEL,  # type: ignore[call-overload]
            messages=messages,  # type: ignore[call-overload]
            temperature=0.7,
            stream=True
        )
        logging.info(f"response={response}")
        tokens = 0
        for chunk in response:
            logging.info(
                f"[LLM][{request_id}] reseponse chunk={chunk}"
            )

            content = getattr(chunk.choices[0].delta, "content", "")
            reasoning = getattr(
                chunk.choices[0].delta, "reasoning_content", "")
            tokens = getattr(chunk.usage, "total_tokens", 0)
            yield ChatResponse(
                content=content,
                reasoning=reasoning,
                done=False
            )

        yield ChatResponse(
            content="",
            reasoning="",
            tokens=tokens,
            done=True
        )

    except Exception as e:
        logging.info(
            f"[LLM][{request_id}] error "
            f"error={str(e)}",
            exc_info=True
        )
        raise
