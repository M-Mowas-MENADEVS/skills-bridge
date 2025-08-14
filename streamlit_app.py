import streamlit as st
import os
import time
import PyPDF2
from docx import Document
from io import BytesIO

# Load API key - works both locally (.env) and on Streamlit Cloud (secrets)
try:
    # Try Streamlit secrets first (for deployment)
    os.environ["TEAM_API_KEY"] = st.secrets["TEAM_API_KEY"]
except:
    # Fall back to .env file (for local development)
    from dotenv import load_dotenv
    load_dotenv()
    os.environ["TEAM_API_KEY"] = os.getenv("TEAM_API_KEY")

# Import agent functions
from agents.job_description_skills_extractor import extract_job_skills
from agents.resume_skills_extractor import extract_resume_skills
from agents.skills_gap_analysis import generate_skills_gaps_analysis
from agents.upskilling import upskilling_recommendations

# Page configuration
st.set_page_config(
    page_title="Skills Bridge - AI Skills Gap Analyzer",
    page_icon="🌉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .stButton > button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-size: 18px;
        padding: 10px;
        border-radius: 10px;
    }
    .stButton > button:hover {
        background-color: #45a049;
    }
    .result-box {
        padding: 20px;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 10px 0;
    }
    .skill-item {
        background-color: #e1e5eb;
        padding: 5px 10px;
        border-radius: 5px;
        margin: 5px;
        display: inline-block;
    }
    </style>
    """, unsafe_allow_html=True)

def extract_text_from_pdf(pdf_file):
    """Extract text from PDF file"""
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page_num in range(len(pdf_reader.pages)):
        page = pdf_reader.pages[page_num]
        text += page.extract_text()
    return text

def extract_text_from_docx(docx_file):
    """Extract text from DOCX file"""
    doc = Document(docx_file)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text

def process_resume_file(uploaded_file):
    """Process uploaded resume file and extract text"""
    if uploaded_file is not None:
        file_extension = uploaded_file.name.split('.')[-1].lower()
        
        if file_extension == 'pdf':
            return extract_text_from_pdf(uploaded_file)
        elif file_extension in ['docx', 'doc']:
            return extract_text_from_docx(BytesIO(uploaded_file.read()))
        elif file_extension == 'txt':
            return str(uploaded_file.read(), "utf-8")
        else:
            st.error("Unsupported file format. Please upload PDF, DOCX, or TXT file.")
            return None
    return None

def main():
    # Header
    st.title("🌉 Skills Bridge")
    st.subheader("AI-Powered Skills Gap Analysis & Career Development Tool")
    
    st.markdown("---")
    
    # Create two columns for input
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📄 Job Description")
        job_description = st.text_area(
            "Paste the job description here:",
            height=300,
            placeholder="Enter the complete job description including requirements, responsibilities, and qualifications..."
        )
    
    with col2:
        st.markdown("### 📋 Resume/CV")
        st.markdown("Upload your resume in PDF, DOCX, or TXT format")
        uploaded_file = st.file_uploader(
            "Choose a file",
            type=['pdf', 'docx', 'doc', 'txt'],
            help="Upload your resume/CV file"
        )
        
        # Display file info if uploaded
        if uploaded_file is not None:
            st.success(f"✅ File uploaded: {uploaded_file.name}")
            file_size = len(uploaded_file.getvalue()) / 1024  # Size in KB
            st.info(f"File size: {file_size:.2f} KB")
    
    st.markdown("---")
    
    # Analysis button
    col_button = st.columns([1, 2, 1])[1]
    with col_button:
        analyze_button = st.button("🔍 Run Skills Gap Analysis", type="primary")
    
    # Process when button is clicked
    if analyze_button:
        # Validate inputs
        if not job_description:
            st.error("⚠️ Please enter a job description")
            return
        
        if not uploaded_file:
            st.error("⚠️ Please upload your resume/CV")
            return
        
        # Extract text from resume
        resume_text = process_resume_file(uploaded_file)
        if not resume_text:
            return
        
        # Create placeholders for results
        st.markdown("---")
        st.markdown("## 📊 Analysis Results")
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Create two columns for results
        result_col1, result_col2 = st.columns(2)
        
        with result_col1:
            gap_container = st.container()
        
        with result_col2:
            rec_container = st.container()
        
        try:
            # Step 1: Extract resume skills
            status_text.text("📋 Extracting skills from resume... (This may take up to 20 seconds)")
            progress_bar.progress(15)
            
            resume_skills = extract_resume_skills(resume_text)
            progress_bar.progress(30)
            
            # Step 2: Extract job skills
            status_text.text("📄 Extracting skills from job description... (This may take up to 20 seconds)")
            
            job_skills = extract_job_skills(job_description)
            progress_bar.progress(45)
            
            # Step 3: Analyze skills gap
            status_text.text("🔍 Analyzing skills gap... (This may take up to 30 seconds)")
            
            skills_gap = generate_skills_gaps_analysis(resume_skills, job_skills)
            progress_bar.progress(70)
            
            # Step 4: Get recommendations
            status_text.text("🎓 Generating upskilling recommendations... (This may take up to 1 minute)")
            
            recommendations = upskilling_recommendations(skills_gap)
            progress_bar.progress(100)
            
            # Clear status
            status_text.text("✅ Analysis complete!")
            time.sleep(1)
            status_text.empty()
            progress_bar.empty()
            
            # Display results
            with gap_container:
                st.markdown("### 🎯 Skills Gap Analysis")
                with st.expander("View Detailed Analysis", expanded=True):
                    st.markdown(skills_gap)
            
            with rec_container:
                st.markdown("### 📚 Upskilling Recommendations")
                with st.expander("View Course Recommendations", expanded=True):
                    st.markdown(recommendations)
            
            # Additional insights section
            st.markdown("---")
            st.markdown("### 💡 Quick Insights")
            
            insight_col1, insight_col2, insight_col3 = st.columns(3)
            
            with insight_col1:
                st.metric("Resume Skills Extracted", "✅ Complete")
            
            with insight_col2:
                st.metric("Job Skills Analyzed", "✅ Complete")
            
            with insight_col3:
                st.metric("Recommendations Generated", "✅ Ready")
            
            # Download results option
            st.markdown("---")
            st.markdown("### 💾 Export Results")
            
            download_col1, download_col2 = st.columns(2)
            
            with download_col1:
                # Create downloadable report
                report_content = f"""SKILLS BRIDGE - ANALYSIS REPORT
{'='*60}

RESUME SKILLS:
{resume_skills}

{'='*60}

JOB DESCRIPTION SKILLS:
{job_skills}

{'='*60}

SKILLS GAP ANALYSIS:
{skills_gap}

{'='*60}

UPSKILLING RECOMMENDATIONS:
{recommendations}
"""
                st.download_button(
                    label="📥 Download Full Report (TXT)",
                    data=report_content,
                    file_name="skills_analysis_report.txt",
                    mime="text/plain"
                )
            
            with download_col2:
                # Create JSON version
                import json
                json_data = json.dumps({
                    "resume_skills": resume_skills,
                    "job_skills": job_skills,
                    "skills_gap": skills_gap,
                    "recommendations": recommendations
                }, indent=2)
                
                st.download_button(
                    label="📥 Download Results (JSON)",
                    data=json_data,
                    file_name="skills_analysis_results.json",
                    mime="application/json"
                )
            
        except Exception as e:
            progress_bar.empty()
            status_text.empty()
            st.error(f"❌ An error occurred during analysis: {str(e)}")
            st.info("Please check your internet connection and try again. The AI agents may take up to 2 minutes to respond.")
    
    # Sidebar with instructions
    with st.sidebar:
        st.markdown("## 📖 How to Use")
        st.markdown("""
        1. **Paste Job Description**: Copy and paste the complete job posting in the left text area
        
        2. **Upload Resume**: Upload your resume/CV in PDF, DOCX, or TXT format
        
        3. **Run Analysis**: Click the "Run Skills Gap Analysis" button
        
        4. **Wait for Results**: The analysis may take up to 2 minutes as it processes through multiple AI agents
        
        5. **Review Results**: 
           - Skills Gap Analysis shows missing skills
           - Recommendations provide learning resources
        
        6. **Export Results**: Download the analysis as TXT or JSON
        """)
        
        st.markdown("---")
        st.markdown("## ⚡ Features")
        st.markdown("""
        - 🤖 AI-powered skill extraction
        - 📊 Semantic skill matching
        - 🎯 Gap identification
        - 📚 Personalized course recommendations
        - 💾 Exportable reports
        """)
        
        st.markdown("---")
        st.markdown("## ⏱️ Processing Time")
        st.info("""
        • Resume Skills: ~20 seconds
        • Job Skills: ~20 seconds  
        • Gap Analysis: ~30 seconds
        • Recommendations: ~1 minute
        • **Total: ~2 minutes**
        """)

if __name__ == "__main__":
    main()