from aixplain.factories import AgentFactory
from aixplain.modules.agent import OutputFormat

def extract_resume_skills(resume_text:str)->str:
    agent = AgentFactory.get("689d0a64686ec479bfc0ba98")

    response = agent.run(
        query=resume_text,
        output_format=OutputFormat.MARKDOWN
    )

    return response.data["output"]