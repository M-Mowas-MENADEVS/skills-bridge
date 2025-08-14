import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
os.environ["TEAM_API_KEY"] = os.getenv("TEAM_API_KEY")

from agents.job_description_skills_extractor import extract_job_skills
from agents.resume_skills_extractor import extract_resume_skills
from agents.skills_gap_analysis import generate_skills_gaps_analysis
from agents.upskilling import upskilling_recommendations


SAMPLE_CV = """
Sarah Johnson
Full Stack Developer | Software Engineer | Python Specialist

CONTACT
Email: sarah.johnson@email.com
Phone: +1-555-123-4567
LinkedIn: linkedin.com/in/sarahjohnson
GitHub: github.com/sarahj

SUMMARY
Experienced Full Stack Developer with 5+ years building scalable web applications. 
Proficient in Python, JavaScript, and cloud technologies. Strong background in 
agile development, API design, and database optimization. Passionate about clean 
code and continuous learning.

TECHNICAL SKILLS
Languages: Python, JavaScript, TypeScript, SQL, HTML5, CSS3
Frameworks: Django, Flask, React, Node.js, Express.js, FastAPI
Databases: PostgreSQL, MongoDB, Redis, MySQL
Cloud & DevOps: AWS (EC2, S3, Lambda), Docker, Kubernetes, CI/CD, Jenkins
Tools: Git, JIRA, Postman, VSCode, PyCharm, Linux
Other: RESTful APIs, GraphQL, Microservices, Unit Testing, TDD

PROFESSIONAL EXPERIENCE

Senior Full Stack Developer | TechCorp Solutions
June 2021 - Present
• Led development of microservices architecture serving 1M+ daily users
• Reduced API response time by 40% through database query optimization
• Mentored junior developers and conducted code reviews
• Implemented CI/CD pipelines reducing deployment time by 60%
• Built React-based admin dashboard for internal tools

Full Stack Developer | Digital Innovations Inc
March 2019 - May 2021  
• Developed RESTful APIs using Django REST Framework
• Created responsive web applications using React and Redux
• Implemented automated testing achieving 85% code coverage
• Collaborated with UX team to improve user experience
• Managed PostgreSQL databases and data migrations

Junior Developer | StartupXYZ
July 2018 - February 2019
• Built features for e-commerce platform using Python/Flask
• Assisted in frontend development with JavaScript and jQuery
• Participated in agile sprints and daily standups
• Fixed bugs and improved application performance

EDUCATION
Bachelor of Science in Computer Science
State University, 2018
GPA: 3.7/4.0

CERTIFICATIONS
• AWS Certified Solutions Architect - Associate (2022)
• Python Professional Certificate (2021)
• React Developer Certification (2020)

PROJECTS
• Open Source Contributor: Contributing to various Python libraries on GitHub
• Personal Blog Platform: Built with Django, PostgreSQL, and React
• Task Management API: RESTful API using FastAPI and MongoDB

SOFT SKILLS
• Team collaboration and leadership
• Problem-solving and analytical thinking  
• Excellent communication skills
• Time management
• Adaptability and continuous learning
• Mentoring and knowledge sharing
"""

SAMPLE_JOB_DESCRIPTION = """
Senior Data Engineer - Analytics Platform

About the Role:
We're looking for a Senior Data Engineer to join our Analytics team and help build 
our next-generation data platform. You'll work with cutting-edge technologies to 
design and implement scalable data pipelines that power business intelligence and 
machine learning initiatives across the organization.

Key Responsibilities:
• Design, build, and maintain robust data pipelines processing TB-scale datasets
• Develop and optimize ETL/ELT processes for real-time and batch data processing
• Build and maintain data warehouses and data lakes on cloud platforms
• Implement data quality monitoring and validation frameworks
• Collaborate with data scientists to enable machine learning workflows
• Create comprehensive documentation and data dictionaries
• Mentor junior team members and promote best practices

Required Technical Skills:
• 5+ years of experience in data engineering or related field
• Strong proficiency in Python and SQL
• Experience with Apache Spark for large-scale data processing
• Hands-on experience with Apache Airflow for workflow orchestration
• Cloud platform expertise (AWS, GCP, or Azure)
• Experience with data warehousing solutions (Snowflake, BigQuery, or Redshift)
• Proficiency in data modeling and database design
• Experience with streaming data (Kafka, Kinesis, or similar)
• Strong understanding of distributed systems and data architecture
• Git version control and CI/CD pipelines

Preferred Technical Skills:
• Experience with dbt (data build tool) for data transformation
• Knowledge of containerization (Docker, Kubernetes)
• Familiarity with data visualization tools (Tableau, Looker, or PowerBI)
• Experience with NoSQL databases (MongoDB, Cassandra)
• Machine learning operations (MLOps) experience
• Experience with data governance and compliance (GDPR, CCPA)

Required Soft Skills:
• Excellent problem-solving and analytical abilities
• Strong communication skills for technical and non-technical audiences
• Self-motivated with ability to work independently
• Collaborative mindset and team player
• Attention to detail and commitment to quality
• Ability to manage multiple priorities in fast-paced environment

Nice-to-Have Soft Skills:
• Leadership experience or interest in team leadership
• Experience working in agile/scrum environments
• Presentation skills for stakeholder meetings
• Mentoring and coaching abilities

What We Offer:
• Competitive salary ($150,000 - $200,000)
• Equity compensation
• Comprehensive health benefits
• Remote-first culture with flexible hours
• Learning and development budget
• Latest MacBook Pro and tech setup
"""

def print_section(title, content):
    """Helper function to print formatted sections"""
    print("\n" + "="*80)
    print(f" {title} ")
    print("="*80)
    print(content)

def main():
    print("\n🚀 SKILLS BRIDGE - AI-Powered Skills Gap Analysis Demo")
    print("="*80)
    
    try:
        print("\n📋 Step 1: Extracting skills from resume...")
        print("-"*40)
        resume_skills = extract_resume_skills(SAMPLE_CV)
        print("✅ Resume skills extracted successfully!")
        print_section("RESUME SKILLS", resume_skills)
        
        print("\n📄 Step 2: Extracting skills from job description...")
        print("-"*40)
        job_skills = extract_job_skills(SAMPLE_JOB_DESCRIPTION)
        print("✅ Job description skills extracted successfully!")
        print_section("JOB DESCRIPTION SKILLS", job_skills)
        
        print("\n🔍 Step 3: Analyzing skills gap...")
        print("-"*40)
        skills_gap = generate_skills_gaps_analysis(resume_skills, job_skills)
        print("✅ Skills gap analysis completed!")
        print_section("SKILLS GAP ANALYSIS", skills_gap)
        
        print("\n🎓 Step 4: Generating upskilling recommendations...")
        print("-"*40)
        recommendations = upskilling_recommendations(skills_gap)
        print("✅ Upskilling recommendations generated!")
        print_section("UPSKILLING RECOMMENDATIONS", recommendations)
        
        print("\n" + "="*80)
        print(" 🎉 ANALYSIS COMPLETE! ")
        print("="*80)
        
        save_results = input("\n💾 Would you like to save the results to a file? (y/n): ")
        if save_results.lower() == 'y':
            results = {
                "resume_skills": resume_skills,
                "job_skills": job_skills,
                "skills_gap_analysis": skills_gap,
                "upskilling_recommendations": recommendations
            }
            
            with open("skills_analysis_results.json", "w") as f:
                json.dump(results, f, indent=2)
            
            with open("skills_analysis_report.txt", "w") as f:
                f.write("SKILLS BRIDGE - ANALYSIS REPORT\n")
                f.write("="*80 + "\n\n")
                f.write("RESUME SKILLS:\n" + resume_skills + "\n\n")
                f.write("="*80 + "\n\n")
                f.write("JOB DESCRIPTION SKILLS:\n" + job_skills + "\n\n")
                f.write("="*80 + "\n\n")
                f.write("SKILLS GAP ANALYSIS:\n" + skills_gap + "\n\n")
                f.write("="*80 + "\n\n")
                f.write("UPSKILLING RECOMMENDATIONS:\n" + recommendations + "\n")
            
            print("✅ Results saved to 'skills_analysis_results.json' and 'skills_analysis_report.txt'")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        print("Please check your API key and internet connection.")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())