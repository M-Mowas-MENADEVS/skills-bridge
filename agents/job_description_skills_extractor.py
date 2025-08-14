from aixplain.factories import AgentFactory
from aixplain.modules.agent import OutputFormat

def extract_job_skills(job_description:str)->str:
    agent = AgentFactory.get("689d120c686ec479bfc0c093")

    response = agent.run(
        query=job_description,
        output_format=OutputFormat.MARKDOWN
    )

    # Access useful response info
    return response.data["output"]