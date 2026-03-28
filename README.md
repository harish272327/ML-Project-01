🏦 Loan Eligibility Predictor
A machine learning web application that predicts loan approval eligibility based on applicant details. Built with Python, scikit-learn (SVC), and Streamlit.

📋 Table of Contents

Demo
Features
Dataset
Model
Project Structure
Installation
Usage
Input Features
Technologies Used
License


🚀 Demo

Fill in applicant details via the Streamlit UI and get instant loan approval predictions.

Show Image

✨ Features

Interactive web UI built with Streamlit
Real-time loan eligibility prediction
Input summary view after prediction
Support for all major applicant attributes (income, credit history, property area, etc.)
Model trained using Support Vector Classifier (SVC)


📊 Dataset

File: train.csv
Records: 614 entries
Target Variable: Loan_Status (Y = Approved, N = Not Approved)

Columns
ColumnDescriptionLoan_IDUnique loan identifierGenderApplicant gender (Male/Female)MarriedMarital status (Yes/No)DependentsNumber of dependents (0, 1, 2, 3+)EducationEducation level (Graduate/Not Graduate)Self_EmployedSelf-employment status (Yes/No)ApplicantIncomeMonthly income of applicantCoapplicantIncomeMonthly income of co-applicantLoanAmountLoan amount requested (in thousands ₹)Loan_Amount_TermLoan repayment term (in months)Credit_HistoryCredit history (1 = Good, 0 = Bad)Property_AreaProperty location (Urban/Semiurban/Rural)Loan_StatusLoan approval status (Y/N) — Target

🤖 Model

Algorithm: Support Vector Classifier (SVC)
Library: scikit-learn
Serialization: pickle (saved as model.pkl)
Training and evaluation are done in the Jupyter Notebook (Untitled29.ipynb)


📁 Project Structure
loan-eligibility-predictor/
│
├── app.py                  # Streamlit web application
├── model.pkl               # Trained SVC model (generate via notebook)
├── train.csv               # Training dataset
├── Untitled29.ipynb        # Model training notebook
└── README.md               # Project documentation

⚙️ Installation
1. Clone the Repository
bashgit clone https://github.com/your-username/loan-eligibility-predictor.git
cd loan-eligibility-predictor
2. Install Dependencies
bashpip install streamlit scikit-learn numpy pandas pickle5
3. Train the Model
Open and run Untitled29.ipynb in Jupyter or Google Colab to generate model.pkl. Make sure model.pkl is placed in the same directory as app.py.

▶️ Usage
bashstreamlit run app.py
Then open your browser and visit http://localhost:8501.

🧾 Input Features
FeatureOptionsGenderMale / FemaleMarriedYes / NoDependents0 / 1 / 2 / 3+EducationGraduate / Not GraduateSelf EmployedYes / NoApplicant IncomeNumeric (₹)Co-applicant IncomeNumeric (₹)Loan AmountNumeric (₹ thousands)Loan Amount Term12 to 480 monthsCredit HistoryGood (1) / Bad (0)Property AreaUrban / Semiurban / Rural

🛠️ Technologies Used

Python 3.x
Streamlit — Web UI
scikit-learn — Machine Learning (SVC)
NumPy — Numerical computation
Pandas — Data manipulation
Pickle — Model serialization
Jupyter Notebook / Google Colab — Model training


📄 License
This project is licensed under the MIT License.

🙌 Acknowledgements

Dataset sourced from the Analytics Vidhya Loan Prediction Dataset
Built with ❤️ using Streamlit
ShareContenttrain_u6lujuX_CVtuZ9i (1).csvcsvapp.py110 linespyUntitled29.ipynb46 linesipynb(function(){function c(){var b=a.contentDocument||a.contentWindow.document;if(b){var d=b.createElement('script');d.nonce='eCBsAQZVRhdZKJ6ZHWXAYw==';d.innerHTML="window.__CF$cv$params={r:'9e35495fa815dc0a',t:'MTc3NDY4Njc3MS4wMDAwMDA='};var a=document.createElement('script');a.nonce='eCBsAQZVRhdZKJ6ZHWXAYw==';a.src='/cdn-cgi/challenge-platform/scripts/jsd/main.js';document.getElementsByTagName('head')[0].appendChild(a);";b.getElementsByTagName('head')[0].appendChild(d)}}if(document.body){var a=document.createElement('iframe');a.height=1;a.width=1;a.style.position='absolute';a.style.top=0;a.style.left=0;a.style.border='none';a.style.visibility='hidden';document.body.appendChild(a);if('loading'!==document.readyState)c();else if(window.addEventListener)document.addEventListener('DOMContentLoaded',c);else{var e=document.onreadystatechange||function(){};document.onreadystatechange=function(b){e(b);'loading'!==document.readyState&&(document.onreadystatechange=e,c())}}}})();# ML-Project-01
