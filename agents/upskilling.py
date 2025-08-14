from aixplain.factories import AgentFactory
from aixplain.modules.agent import OutputFormat

def upskilling_recommendations(skill_gaps:str)->str:
    agent = AgentFactory.get("689d881008d90b9df2c31bdb")

    response = agent.run(
        query=skill_gaps,
        output_format=OutputFormat.MARKDOWN
    )

    return response.data["output"]