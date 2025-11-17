from fastapi import FastAPI
from app.api import routes as api_routes # 导入我们的 API 路由

# 创建 FastAPI 应用实例
app = FastAPI(
    title="Cohere Chat API Service",
    description="A simple API service to proxy Cohere chat models, inspired by hajimi.",
    version="1.0.0"
)

# 将 api/routes.py 中定义的所有路由包含进来
# prefix="/api/cohere" 意味着 /chat 路由会变为 /api/cohere/chat
# 这是一种很好的做法，可以为您的 API 添加版本或命名空间
app.include_router(api_routes.router, prefix="/api/cohere")

# Render 部署必备的健康检查端点
@app.get("/health", tags=["System"])
def health_check():
    """Render 用来检查服务是否正常运行的端点。"""
    return {"status": "ok"}

@app.get("/", tags=["System"])
def read_root():
    """根路径，提供简单的 API 描述或导航。"""
    return {"message": "Welcome to the Cohere API service. Visit /docs for API documentation."}