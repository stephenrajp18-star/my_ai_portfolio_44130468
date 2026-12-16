# 🏨 HotelIQ – AI-Powered Hotel Review Intelligence

<p align="center">
  <strong>Transforming Customer Reviews into Actionable Hotel Management Insights</strong>
</p>

<p align="center">
  <a href="https://hoteliq-review-analyzer.streamlit.app/">🚀 Live Demo</a>
</p>

---

## 📌 Project Overview

**HotelIQ** is an AI-powered hotel review intelligence platform designed to analyze customer feedback, automatically extract complaints, classify them by department and severity, and generate professional management responses.

The application combines Generative AI and data analytics to help hotel management understand customer concerns, identify recurring operational issues and make data-driven decisions.

Built using Python, Streamlit, Pandas and the Groq API, HotelIQ transforms unstructured customer reviews into structured and actionable insights through an interactive dashboard.

## 🎯 Problem Statement

Hotels receive large volumes of customer reviews containing valuable information about service quality, customer satisfaction and operational issues.

Manually analyzing these reviews is time-consuming and makes it difficult to identify recurring complaints, determine their severity and assign them to the appropriate departments.

HotelIQ addresses this challenge by automating customer review analysis using Generative AI. It extracts meaningful complaints, categorizes them into hotel departments, assigns severity levels, identifies supporting evidence and generates professional management responses.

The platform also provides analytical dashboards to help hotel management monitor customer satisfaction and identify areas requiring improvement.

## ✨ Key Features

- **CSV Dataset Upload:** Upload hotel review datasets through the interactive dashboard.
- **Data Validation:** Validate required columns, missing values, duplicate review IDs and rating ranges.
- **Review Analytics:** Calculate average ratings and analyze branch-wise and monthly performance.
- **AI Complaint Extraction:** Automatically identify complaints from customer reviews.
- **Department Classification:** Categorize complaints into:
  - Housekeeping
  - Front Desk
  - Food
  - Maintenance
  - Billing
- **Severity Classification:** Assign Low, Medium, High or Critical severity based on the extraction configuration.
- **Evidence Identification:** Extract supporting phrases from original customer reviews.
- **Management Response Generation:** Generate empathetic and professional responses using Generative AI.
- **Reports and Export:** Analyze complaint distributions and export processed data as CSV files.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| Groq API | Generative AI inference |
| OpenAI GPT-OSS 120B | AI model used through Groq |
| JSON | Structured complaint extraction results |
| CSV | Input dataset and report exports |
| Python-dotenv | Local environment variable management |

## 🏗️ System Architecture

```text
          Hotel Review Dataset
                  |
                  v
             CSV Upload
                  |
                  v
        Data Validation & Cleaning
                  |
                  v
          Pandas Data Processing
                  |
          +-------+--------+
          |                |
          v                v
    Review Analytics    AI Processing
                           |
                           v
                     Groq API
                           |
                           v
                  GPT-OSS 120B Model
                           |
                           v
                 Complaint Extraction
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
        Department     Severity       Evidence
       Classification Classification Identification
             |             |             |
             +-------------+-------------+
                           |
                           v
                Management Response
                     Generation
                           |
                           v
                 Streamlit Dashboard
                           |
                           v
                  Reports & CSV Export
```

## ⚙️ Working Flow

1. The user uploads a hotel review CSV dataset.
2. The application validates the dataset structure and required fields.
3. Pandas processes the uploaded data for analytical calculations.
4. Customer reviews are sent to the configured Groq AI model for complaint analysis.
5. The AI identifies complaints and assigns departments and severity levels.
6. Supporting evidence is extracted from the original review text.
7. The management response module generates a professional response for a selected review.
8. The dashboard displays analytical insights and complaint reports.
9. Users can export processed complaint information for further analysis.

## 📂 Dataset Information

The project uses a hotel review dataset containing 100 review records across 42 hotel branches.

### Input Dataset Schema

| Column | Description |
|---|---|
| review_id | Unique review identifier |
| hotel_branch | Hotel branch name |
| stay_month | Month of customer stay |
| rating | Customer rating |
| review_text | Original customer review |

### Example Input

```csv
review_id,hotel_branch,stay_month,rating,review_text
REV001,Chennai Central,November,2,"The bathroom was dirty and AC was not working."
```

### AI Output

The complaint extraction module produces structured results containing:

- Review identifier
- Extracted complaint
- Responsible department
- Severity level
- Supporting evidence

The extraction results are stored in JSON format for further analysis.

## 📊 Project Results

Based on the currently processed project dataset:

| Metric | Result |
|---|---:|
| Total Reviews | 100 |
| Hotel Branches | 42 |
| Average Rating | 3.84 / 5 |
| Extracted Complaints | 73 |

### Department-wise Complaint Distribution

| Department | Complaints |
|---|---:|
| Maintenance | 55 |
| Front Desk | 11 |
| Food | 4 |
| Housekeeping | 3 |
| Billing | 0 |
| **Total** | **73** |

*These results are specific to the current dataset and AI extraction run. Results may vary with different datasets or model outputs.*

## 📁 Project Structure

```text
mini_project/
│
├── app.py
├── groq_client.py
├── complaint_extractor.py
├── management_response.py
├── batch_extractor.py
├── analyze_complaints.py
│
├── data/
│   ├── hotel_reviews_ai22_dataset.csv
│   ├── complaint_extraction_results_v2.json
│   ├── complaint_extraction_results.json
│   └── complaints_analysis_v2.csv
│
├── prompts/
│   ├── complaint_extraction.txt
│   └── management_response.txt
│
├── test_extractor.py
├── test_groq.py
├── test_management_response.py
├── TESTING_REPORT.md
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip package manager
- Groq API key
- Git

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project Directory

```bash
cd mini_project
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual `.env` file or API key to GitHub.

For Streamlit Community Cloud, configure `GROQ_API_KEY` through the application's Secrets settings.

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

The project includes testing scripts for complaint extraction, Groq API connectivity and management response generation.

Available test files:

- `test_extractor.py`
- `test_groq.py`
- `test_management_response.py`

The testing process includes positive reviews, multiple complaints, billing issues, maintenance problems and reviews without genuine complaints.

Refer to `TESTING_REPORT.md` for the documented testing results.

## 🔐 Responsible AI and Security

- API credentials are managed through environment variables and Streamlit Secrets.
- API keys must never be committed to public repositories.
- Guest-identifying information should be removed before external AI processing.
- AI-generated complaints and severity classifications should be reviewed by hotel management.
- Generated management responses should be checked before being sent to customers.

## 🔮 Future Enhancements

- Real-time review collection through authorized external APIs.
- Multilingual customer review analysis.
- Advanced sentiment analysis.
- Predictive analytics for recurring hotel complaints.
- Automatic notifications to responsible departments.
- Complaint resolution and tracking system.
- Database integration for persistent storage.
- Role-based access for hotel administrators and department managers.
- Advanced reporting and PDF export.

## 🎯 Conclusion

HotelIQ demonstrates the practical application of Generative AI and data analytics in the hospitality industry.

By automating complaint extraction, department classification, severity assessment and management response generation, the platform helps transform unstructured customer feedback into meaningful operational insights.

The project provides a foundation for intelligent hotel review management and demonstrates how AI can support better customer experiences and data-driven decision-making.

---

## 🌐 Live Application

**Try HotelIQ here:**

https://hoteliq-review-analyzer.streamlit.app/

---

## 👨‍💻 Developer

**Stephen Raj**

Electronics and Communication Engineering

Sathyabama Institute of Science and Technology

**Project:** HotelIQ – AI-Powered Hotel Review Intelligence

---

<p align="center">
  ⭐ If you find this project interesting, consider giving the repository a star!
</p>
