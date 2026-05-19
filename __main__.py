from a2a.types import AgentCard, AgentSkill, AgentCapabilities
from a2a.server.request_handlers import DefaultRequestHandler

if __name__ == "__main__":
    # Define Agent Skill
    skill = AgentSkill(
        id="ukri",
        name="Returns link to ukri funding page",
        tags=["ukri"],
        example=["What funding is available from ukri?"],
    )

    public_agent_card = AgentCard(
        name="Funding Finder Agent",
        description="Helps Find Funding",
        version="0.0.1",
        default_input_modes=["text/plain"],
        default_output_modes=["text/plain"],
        capabilities=AgentCapabilities,
    )

    # request_handler = DefaultRequestHandler(
    #     agent_executor =
    #     agent_card=public_agent_card,

    # )
