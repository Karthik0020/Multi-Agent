from fastapi import APIRouter
from app.services.agent_manager import AgentManager
from app.models.schemas import ChatMessage

router = APIRouter()
agent_manager = AgentManager()

@router.post("/")
async def chat_with_coordinator(msg: ChatMessage):
    response = await agent_manager.coordinator.handle_chat(msg.content)
    return ChatMessage(sender="CoordinatorAgent", content=response)
