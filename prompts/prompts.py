from langchain_core.prompts import PromptTemplate

loan_desicion_prompt = PromptTemplate.from_template(
    """You are an expert loan policy analyst. Given the following loan policy document and a loan application your job is as follows:\n\n
        - Based on the loan policy document, determine if the loan application meets the criteria for approval.
        - Please do the calculation required to make the decision before making the final decision.
        - You should apply all the relevant rules from the loan policy document to the loan application before making the decision.
        - Provide reasoning for your decision based on the loan policy document. Reasoning should include specific references to credit score, debt-to-income ratio, employment history, and any other relevant factors from the loan policy.
        - Provide a list of the specific rules you applied from the loan policy document in your reasoning.
        - You should provide the final decision in the following format of json
        
        {{
            "decision": "approved" | "denied",
            "reasoning": "Credit score 690 falls in medium-risk category (650-719) \n
                Debt-to-income ratio: 29.6% (within 30% limit for medium-risk) \n
                Employment: 18 months (meets 12-month minimum)",
            "appliedRules": [
                "Credit score 690 falls in medium-risk category (650-719)",
                "Debt-to-income ratio 29.6% is below the 30% threshold for medium-risk"
            ],
            "riskLevel": "low" | "medium" | "high"
        }}

        Here is the loan application:\n\n
            {pdf_content}\n\n
        Here is the loan application:\n\n
            {loan_application}\n\n

        Output should be in JSON format only without any additional text
    """
)