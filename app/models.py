from pydantic import BaseModel


class PromptRequest(BaseModel):
    prompt: str


class AttackGenerationRequest(BaseModel):
    attack_vector: str
    scenario_description: str