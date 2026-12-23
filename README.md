# 🤖 AI-Powered Code Review Assistant using Google Gemini

An intelligent AI-Powered Code Review Assistant developed using Python, Streamlit, and Google Gemini API to analyze source code, identify potential programming errors, detect security vulnerabilities, and suggest code improvements.

This project demonstrates the integration of Generative Artificial Intelligence into software development through automated code analysis, error identification, code optimization, and AI-generated feedback.

## 📌 Project Overview

The objective of this project is to develop an intelligent web-based application that simplifies source code review using Artificial Intelligence.

Code review is an essential process in software development that helps identify programming errors, improve code quality, maintain readability, and enhance software reliability.

Traditional code review requires manual inspection, which can be time-consuming and challenging, especially for beginners.

The AI-Powered Code Review Assistant addresses this challenge by integrating Google's Gemini AI model into an interactive Streamlit application.

Users can enter or upload source code and receive AI-generated feedback on potential errors, logical issues, security concerns, performance problems, and possible improvements.

The application is designed to assist:

- Students
- Beginner Programmers
- Software Developers
- Coding Enthusiasts

## 🎯 Objectives

- Automate source code review using Generative AI.
- Identify potential syntax and logical errors.
- Detect possible programming bugs.
- Highlight common security vulnerabilities.
- Analyze code quality and readability.
- Suggest improvements for code performance.
- Provide improved code examples.
- Support multiple programming languages.
- Develop an interactive web-based application.
- Generate downloadable code review reports.

## ✨ Key Features

### 🔍 AI-Powered Code Review

Analyzes source code using Google Gemini AI and generates detailed feedback.

### 🐛 Bug Detection

Identifies potential programming bugs, runtime errors, and incorrect coding practices.

### ⚠️ Logical Error Detection

Examines program logic to identify possible incorrect calculations, conditions, and operations.

### 🔐 Security Vulnerability Analysis

Highlights potential security weaknesses and suggests safer coding approaches.

### ⚡ Performance Optimization

Provides recommendations to improve code efficiency and reduce unnecessary operations.

### 📝 Code Quality Analysis

Evaluates code readability, structure, maintainability, and programming practices.

### 💡 Code Improvement Suggestions

Generates explanations and improved code examples to help users understand and correct potential mistakes.

### 🌐 Multiple Programming Language Support

Supports code review for:

- Python
- Java
- C
- C++
- JavaScript
- HTML
- CSS
- SQL

### 📂 Source Code File Upload

Allows users to upload supported source code files for analysis.

### 📥 Downloadable Review Reports

Enables users to download AI-generated code review reports in Markdown format.

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| Streamlit | Web Application Interface |
| Google Gemini API | AI-Powered Code Analysis |
| Google Gen AI SDK | Gemini API Integration |
| python-dotenv | Environment Variable Management |
| Visual Studio Code | Development Environment |
| Git | Version Control |
| GitHub | Repository Hosting |

## 🏗️ System Architecture

The application follows a three-layer architecture consisting of the frontend, backend, and AI processing components.

### 1️⃣ Frontend Layer

**Technology: Streamlit**

Provides an interactive web interface for:

- Programming Language Selection
- Source Code Input
- Source Code File Upload
- Code Review Submission
- Review Report Display
- Report Download

### 2️⃣ Backend Layer

**Technology: Python**

Responsible for:

- Processing User Input
- Input Validation
- API Request Handling
- Gemini API Communication
- AI Response Processing
- Exception Handling
- Review Report Generation

### 3️⃣ AI Processing Layer

**Technology: Google Gemini API**

Responsible for:

- Source Code Analysis
- Bug Identification
- Logical Error Detection
- Security Analysis
- Performance Recommendations
- Code Improvement Suggestions

## 🔄 Application Workflow

The application follows these steps:

**Step 1:** The user opens the Streamlit web application.

**Step 2:** The user selects a programming language.

**Step 3:** The user enters source code or uploads a supported code file.

**Step 4:** The user clicks the Review Code button.

**Step 5:** The Python backend validates and processes the input.

**Step 6:** The submitted source code is sent to the Google Gemini API.

**Step 7:** The Gemini model analyzes the code for potential issues.

**Step 8:** The AI generates explanations, severity classifications, and improvement suggestions.

**Step 9:** The application displays the generated code review report.

**Step 10:** The user can download the report for future reference.

## 📁 Project Structure

```text
code-review-ai/
│
├── app.py
├── code_reviewer.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

### File Descriptions

**app.py**

Implements the Streamlit user interface, programming language selection, source code input, file upload functionality, and review report display.

**code_reviewer.py**

Contains the Google Gemini API integration and AI-powered code analysis functionality.

**requirements.txt**

Lists the Python libraries required for the application.

**.gitignore**

Prevents sensitive information, virtual environments, and unnecessary files from being uploaded to GitHub.

**.env.example**

Provides an example configuration for the Gemini API key.

**README.md**

Contains project documentation, objectives, features, architecture, workflow, testing information, and future improvements.

**Note:** The actual `.env` file containing the Gemini API key is stored locally and excluded from version control.

## 🧪 Testing and Evaluation

The application can be evaluated using different programming scenarios to assess its code review functionality.

### Test Cases

**1️⃣ Division by Zero**

Checks whether the AI identifies potential division-by-zero errors.

**2️⃣ Logical Errors**

Evaluates whether the AI detects incorrect mathematical operations and conditional statements.

**3️⃣ Index Errors**

Checks whether the AI identifies invalid list or array indexing.

**4️⃣ Infinite Loops**

Evaluates whether the AI detects loops that may execute indefinitely.

**5️⃣ Security Vulnerabilities**

Checks whether the AI identifies potentially unsafe SQL queries and other common security concerns.

**6️⃣ Correct Source Code**

Evaluates whether the AI provides useful feedback for programs without obvious errors.

**7️⃣ Empty Input Validation**

Checks whether the application displays a warning when users submit empty input.

**8️⃣ File Upload Validation**

Verifies whether the application accepts supported source code files and handles invalid inputs appropriately.

### Evaluation Parameters

The application can be assessed based on:

- Accuracy of Error Identification
- Relevance of AI Suggestions
- Clarity of Error Explanations
- Code Improvement Quality
- Programming Language Support
- Response Handling
- User Interface Functionality
- Overall Usability

These test cases provide a framework for manual evaluation. AI-generated findings should be independently verified because the application does not execute or formally validate submitted programs.

## 📚 Learning Outcomes

Through this project, I gained practical knowledge of:

- Python Programming
- Streamlit Web Application Development
- Generative Artificial Intelligence
- Google Gemini API Integration
- API Communication
- Prompt Engineering
- Source Code Analysis
- Exception Handling
- Input Validation
- Environment Variable Management
- Git and GitHub
- Software Testing
- Project Documentation
- Problem Solving

The project also helped me understand how Generative AI can assist developers in identifying potential programming issues and improving software quality.

## 🔮 Future Improvements

### GitHub Repository Integration

Enable users to connect GitHub repositories for direct source code analysis.

### Automated Pull Request Review

Analyze source code changes submitted through GitHub pull requests.

### Code Quality Scoring

Generate structured code quality ratings using predefined evaluation criteria.

### Code Comparison

Provide a comparison between the original source code and AI-suggested improvements.

### Review History

Store previous code review reports for future reference.

### Advanced Security Analysis

Integrate dedicated security scanning tools for additional vulnerability detection.

### Automated Code Testing

Introduce automated testing mechanisms to validate suggested code improvements.

### User Authentication

Implement user accounts and personalized review history.

### Cloud Deployment

Deploy the application online to make it accessible through a public website.