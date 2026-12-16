# 🏨 HotelIQ – AI-Powered Hotel Review Intelligence

HotelIQ is an AI-powered hotel review analysis system that extracts customer complaints, identifies responsible departments, classifies complaint severity, and generates professional management responses.

Built using Python, Streamlit, Pandas and Groq API.

🚀 **Live Demo:** https://hoteliq-review-analyzer.streamlit.app

An AI-powered platform for hotel review analysis, complaint extraction, severity classification, and management response generation.

## 🚀 Features

- **CSV Upload:** Upload and validate hotel review datasets.
- **Review Explorer:** Search and explore customer reviews.
- **Hotel Analytics:** Analyze ratings by hotel branch and month.
- **AI Complaint Extraction:** Extract genuine complaints from customer reviews.
- **Department Classification:**Categorize complaints into:
  - Housekeeping
  - Front Desk
  - Food
  - Maintenance
  - Billing
- **Severity Classification:** Low, Medium, High and Critical.
- **Evidence Extraction:** Display exact phrases supporting extracted complaints.
- **Management Response Generator:** Generate professional responses to customer complaints.
- **Reports:** Download complaint and review analysis as CSV files.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web dashboard |
| Pandas | Data processing and analytics |
| Groq API | AI-powered complaint extraction and response generation |
| JSON | Structured AI output |
| CSV | Dataset storage and reporting |

## 📁 Project Structure

```text
Hotel_Review_Complaint_Extractor/
│
├── data/
│   ├── complaint_extraction_results_v2.json
│   ├── extraction_errors_v2.json
│   └── complaints_analysis_v2.csv
│
├── prompts/
│   ├── complaint_extraction.txt
│   └── management_response.txt
│
├── app.py
├── groq_client.py
├── complaint_extractor.py
├── management_response.py
├── batch_extractor.py
├── analyze_complaints.py
├── test_extractor.py
├── test_management_response.py
├── TESTING_REPORT.md
├── requirements.txt
├── .env
└── .gitignore
```

## 📊 Dataset

The project uses a dataset containing:

- 100 hotel reviews
- 42 hotel branches
- Review ratings
- Stay months
- Original review text

The dataset contains synthetic reviews and public-review summaries. These should not be represented as 100 verified verbatim customer reviews.

## 🧠 AI Complaint Extraction

The system uses Groq's `openai/gpt-oss-120b` model to identify genuine hotel complaints.

Each extracted complaint contains:

- Review ID
- Complaint description
- Department
- Severity
- Supporting evidence

The system validates the AI-generated JSON and checks whether evidence phrases occur in the original review.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Hotel_Review_Complaint_Extractor
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

## 🧪 Testing

The project includes:

- Complaint extraction test cases
- Positive and negative review testing
- Multiple complaint testing
- Department classification testing
- Evidence validation
- Management response testing

Refer to `TESTING_REPORT.md` for testing details and limitations.

## 🔐 Responsible AI

- API keys are stored in environment variables.
- Guest names and confidential information should be removed before sending reviews to the AI service.
- AI-generated results should be reviewed before operational decisions.
- Management responses should be reviewed before being sent to customers.
- The system avoids inventing compensation promises or admitting legal liability.

## 🔮 Future Enhancements

- Real-time hotel review integration
- Multilingual complaint extraction
- Advanced sentiment analysis
- Complaint trend prediction
- Email notifications for high-severity complaints
- Department performance tracking
- Authentication and role-based access

## 👨‍💻 Project

**Project Name:** HotelIQ – AI-Powered Hotel Review Intelligence

**Category:** Generative AI / Natural Language Processing

**Built with:** Python, Streamlit, Pandas and Groq API
