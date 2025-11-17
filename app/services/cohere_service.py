import cohere
import os
from cohere.core.api_error import ApiError # 用于捕获 API 错误
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量 (在本地测试时需要)
load_dotenv() 

COHERE_API_KEY = os.environ.get("COHERE_API_KEY")

if not COHERE_API_KEY:
    print("Warning: COHERE_API_KEY is not set. Service may fail.")
    # 在生产环境中，您可能希望这里直接 raise ValueError

# 初始化 Cohere 客户端
# 最好在服务启动时只初始化一次
try:
    co = cohere.ClientV2(os.environ.get("COHERE_API_KEY"))

    if not COHERE_API_KEY:
        print("Warning: COHERE_API_KEY is not set in environment.")
except Exception as e:
    print(f"Failed to initialize Cohere client: {e}")
    co = None

def get_chat_response(messages: list[dict], model: str) -> str:
    """
    调用 Cohere API 并返回文本回复。
    """
    if co is None:
        raise ValueError("Cohere client is not initialized. Check API key.")
        
    try:
        # 调用 Cohere Chat API
        response = co.chat(
            model=model,
            messages=messages,
            # 您可以在这里添加更多参数，如 temperature=0.7
        )
        
        return response.message.content[0].text
        
    except ApiError as e:
          # 处理来自 Cohere 的特定 API 错误
        error_message = f"Cohere API Error: {e.message}"
        print(error_message)
        return error_message  # 返回错误消息，而不是抛出异常
    except Exception as e:
        # 处理其他意外错误
        error_message = f"An unexpected error occurred: {e}"
        print(error_message)
        return "An internal server error occurred."