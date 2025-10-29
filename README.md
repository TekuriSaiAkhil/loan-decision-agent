# 🧠 Loan Policy Underwriting Agent

An AI-powered loan decision system that reads a **loan policy PDF**, interprets underwriting guidelines, and evaluates **loan applications** automatically using Google’s **Gemini 2.5 Flash** model via **LangChain**.

---

## ⚙️ Tools & Libraries Used

- **Python 3.10+**
- **LangChain** – to create the LLM chain for reasoning over PDF rules
- **langchain_google_genai** – for Gemini model integration
- **dotenv** – to manage environment variables securely (`GOOGLE_API_KEY`)
- **pypdf / fitz (PyMuPDF)** – for reading and parsing PDF content
- **argparse** – for command-line argument parsing
- **JSON** – for structured loan application data handling

---

## 🧩 Architecture & Thought Process

### 1. Input Stage
- Accepts two main inputs:
  - A **policy document (PDF)** containing underwriting criteria.
  - A **loan application JSON** with applicant data (credit score, income, debt, etc.).

### 2. Parsing Stage
- `pdf_parser.py` reads and extracts relevant text from the PDF file.
- The extracted text is then used as the context for the LLM.

### 3. Prompt Engineering
- `prompts.py` defines a reusable **LangChain PromptTemplate** that instructs the model to:
  - Analyze the rules from the policy.
  - Apply them logically to the loan applicant’s profile.
  - Output a decision with reasoning (e.g., *approve*, *reject*, *further review*).

### 4. Inference Stage
- `main.py` loads the environment, reads inputs, and constructs the chain:
  - `loan_desicion_prompt | llm`
- The Gemini model applies the rules to the applicant data and returns a decision.

### 5. Output
- The final output includes:
  - Approval status
  - Explanation of the decision (e.g., DTI threshold exceeded, credit score band mismatch)

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone git@github.com:TekuriSaiAkhil/loan-decision-agent.git
```

### 2. Create virtual env and Install dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

*(Make sure your `requirements.txt` includes `langchain`, `langchain_google_genai`, `pypdf`, and `python-dotenv`.)*

### 3. Set up your environment
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_google_api_key_here
```

### 4. Prepare your inputs
- Loan policy file: `loan_policy.pdf`
- Loan application file: `loan_application.json`
  ```json
  {
    "creditScore": 690,
    "annualIncome": 85000,
    "monthlyDebt": 2100
  }
  ```

### 5. Run the program
```bash
python main.py --loan-policy loan_policy.pdf --loan-application loan_application.json
```

---

## 🧠 Potential Future Improvements

- **Automated PDF Rule Extraction:** Use an embedding-based approach to segment and semantically cluster policy clauses.
- **Multi-File Support:** Handle multiple policy PDFs with hierarchical logic merging.
- **Interactive Streamlit Dashboard:** Visualize policy criteria and simulate applicant scenarios dynamically.
- **Confidence Scoring:** Assign confidence levels to each model-based decision.
- **Integration with Loan APIs:** Connect to real-world loan systems or databases.

---

## ⚠️ Challenges Faced

- Parsing inconsistently formatted PDFs (bullet points, tables, etc.)
- Prompt consistency and output formatting across policy variations
- Handling vague or overlapping policy conditions
