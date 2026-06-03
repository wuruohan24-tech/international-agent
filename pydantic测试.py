from pydantic import BaseModel

class CampaignState(BaseModel):
    title: str
    content: str
    country: str
    
state = CampaignState(
    title="中国高铁",
    content="中国高铁发展迅速",
    country="Malaysia"
)

print(state)