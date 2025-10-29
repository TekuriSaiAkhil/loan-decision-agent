import os
import json
import argparse
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI

from parsers.pdf_parser import read_pdf
from prompts.prompts import loan_desicion_prompt


def main(loan_policy_path, loan_application_path):

    # -----------------------------
    # Load environment variables
    # -----------------------------
    load_dotenv()
    assert os.getenv("GOOGLE_API_KEY"), "Set GOOGLE_API_KEY in your .env file"

    # -----------------------------
    # Initialize Gemini model
    # -----------------------------
    llm = GoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
    )

    # -----------------------------
    # Read inputs
    # -----------------------------
    pdf_content = read_pdf(loan_policy_path)

    with open(loan_application_path, "r") as f:
        loan_application = json.load(f)

    # -----------------------------
    # Run LLM Chain
    # -----------------------------
    chain = loan_desicion_prompt | llm
    result = chain.invoke({
        "pdf_content": pdf_content,
        "loan_application": json.dumps(loan_application, indent=2)
    })

    # -----------------------------
    # Output result
    # -----------------------------
    print(result)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Loan Policy Underwriting Agent using Gemini via LangChain"
    )
    parser.add_argument(
        "--loan-policy",
        required=True,
        help="Path to the loan policy PDF file"
    )
    parser.add_argument(
        "--loan-application",
        required=True,
        help="Path to the loan application JSON file"
    )
    args = parser.parse_args()
    main(args.loan_policy, args.loan_application)
