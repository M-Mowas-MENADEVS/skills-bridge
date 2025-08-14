# 🌉 Skills Bridge - AI-Powered Skills Gap Analyzer

An intelligent career development tool that analyzes the gap between your current skills and job requirements, providing personalized upskilling recommendations.

## 🚀 Features

- **AI-Powered Skill Extraction**: Automatically extracts skills from resumes and job descriptions
- **Smart Gap Analysis**: Identifies missing required and optional skills
- **Personalized Learning Paths**: Recommends courses from Udemy, Coursera, and YouTube
- **Multiple File Formats**: Supports PDF, DOCX, and TXT resume uploads
- **Export Options**: Download analysis as TXT report or JSON data

## 📋 Prerequisites

- Python 3.8+
- aiXplain API key (Team API key required)

## 🛠️ Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/skills-bridge.git
cd skills-bridge
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your API key:
   - Create a `.env` file in the root directory
   - Add your aiXplain API key:
   ```
   TEAM_API_KEY=your_api_key_here
   ```

## 🎯 Usage

### Run the Streamlit Web App:
```bash
streamlit run streamlit_app.py
```

### Run the CLI Demo:
```bash
python main.py
```

## 🏗️ Project Structure

```
skills-bridge/
├── agents/                      # AI agent modules
│   ├── job_description_skills_extractor.py
│   ├── resume_skills_extractor.py
│   ├── skills_gap_analysis.py
│   └── upskilling.py
├── streamlit_app.py             # Streamlit web application
├── main.py                      # CLI demo application
├── requirements.txt             # Python dependencies
├── .env                         # API key (create this)
└── README.md                    # This file
```

## ⏱️ Processing Time

The analysis process involves multiple AI agents and typically takes:
- Resume Skills Extraction: ~20 seconds
- Job Skills Extraction: ~20 seconds  
- Gap Analysis: ~30 seconds
- Course Recommendations: ~1 minute
- **Total: ~2 minutes**

## 🚀 Deployment to Streamlit Cloud

1. Push your code to GitHub (excluding `.env` file)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Deploy your app
5. Add your API key in Streamlit secrets:
   - Go to App Settings > Secrets
   - Add: `TEAM_API_KEY = "your_api_key_here"`

## 🔒 Security

- Never commit your `.env` file to version control
- Use Streamlit secrets for deployment
- Keep your API key confidential

## 📝 License

MIT License

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues or questions, please open an issue on GitHub.