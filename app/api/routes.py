from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.cohere_service import get_chat_response

# APIRouter 就像一个“微型”的 FastAPI 应用，专门用来组织路由
router = APIRouter()

# --- Pydantic 模型 (数据验证) ---
# 定义 API 应该接收和发送的 JSON 结构

class Message(BaseModel):
    role: str # "user", "system", "assistant"
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]
    model: str = "command-r" # 默认模型

class ChatResponse(BaseModel):
    response: str
    model: str

# --- API 端点 (Endpoint) ---

@router.post("/chat", response_model=ChatResponse)
async def handle_chat_request(request: ChatRequest):
    """
    接收聊天请求，调用 Cohere 服务，并返回响应。
    """
    try:
        # 将 Pydantic 消息模型转换为 Cohere API 接受的字典列表
        # (使用 .model_dump() 是 Pydantic v2 的标准做法)
        cohere_messages = [m.model_dump() for m in request.messages]
        
        # 调用封装好的服务逻辑
        response_text = get_chat_response(
            messages=cohere_messages,
            model=request.model
        )
        
        return ChatResponse(
            response=response_text,
            model=request.model
        )
        
    except Exception as e:
        # 如果 cohere_service 中发生任何错误，捕获它并返回 HTTP 错误
        raise HTTPException(status_code=500, detail=str(e))