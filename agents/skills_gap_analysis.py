from aixplain.factories import AgentFactory
from aixplain.modules.agent import OutputFormat

def generate_skills_gaps_analysis(resume_skills, job_skills):
    agent = AgentFactory.get("689d16ed686ec479bfc0c43b")

    response = agent.run(
        query=f"Resume Skills: {resume_skills}.\n Job Description Skills: {job_skills}",
        output_format=OutputFormat.MARKDOWN
    )

    return response.data["output"]