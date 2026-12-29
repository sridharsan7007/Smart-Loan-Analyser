from loan_engine import LoanApplicant, LoanAnalyzer


# Create the loan analyzer
analyzer = LoanAnalyzer()


print("=" * 50)
print("       SMART LOAN RISK ANALYZER")
print("=" * 50)

print("\nEnter Applicant Details")
print("-" * 50)


# --------------------------------------------------
# Get input from user
# --------------------------------------------------

applicant_id = input("Applicant ID: ")

monthly_income = float(
    input("Monthly Income: ")
)

existing_loan_amount = float(
    input("Existing Loan Amount: ")
)

existing_emi = float(
    input("Existing EMI: ")
)

credit_score = int(
    input("Credit Score: ")
)

employment_experience = float(
    input("Employment Experience (years): ")
)

requested_loan_amount = float(
    input("Requested Loan Amount: ")
)

requested_tenure = int(
    input("Requested Tenure (months): ")
)

other_monthly_commitments = float(
    input("Other Monthly Commitments: ")
)


# --------------------------------------------------
# Create applicant
# --------------------------------------------------

applicant = LoanApplicant(
    applicant_id=applicant_id,
    monthly_income=monthly_income,
    existing_loan_amount=existing_loan_amount,
    existing_emi=existing_emi,
    credit_score=credit_score,
    employment_experience=employment_experience,
    requested_loan_amount=requested_loan_amount,
    requested_tenure=requested_tenure,
    other_monthly_commitments=other_monthly_commitments
)


# --------------------------------------------------
# Analyze applicant
# --------------------------------------------------

result = analyzer.analyze(applicant)


# --------------------------------------------------
# Display result
# --------------------------------------------------

print("\n")
print("=" * 50)
print("             LOAN ANALYSIS")
print("=" * 50)


if not result["success"]:

    print("\n❌ INPUT VALIDATION FAILED")

    for error in result["errors"]:
        print(" -", error)

else:

    print(
        f"\nApplicant ID: "
        f"{result['applicant_id']}"
    )

    print(
        f"Risk Score: "
        f"{result['risk_score']}/100"
    )

    print(
        f"Classification: "
        f"{result['classification']}"
    )
    print(
    f"Recommendation: "
    f"{result['recommendation']}"
)

    print("\nFinancial Analysis")
    print("-" * 50)

    analysis = result["financial_analysis"]

    print(
        f"Existing Obligations: "
        f"₹{analysis['existing_obligations']:,.2f}"
    )

    print(
        f"Requested EMI: "
        f"₹{analysis['requested_emi']:,.2f}"
    )

    print(
        f"Total Monthly Obligations: "
        f"₹{analysis['total_monthly_obligations']:,.2f}"
    )

    print(
        f"Future Obligation Ratio: "
        f"{analysis['future_obligation_ratio']:.2f}%"
    )

    print(
        f"Repayment Capacity: "
        f"₹{analysis['repayment_capacity']:,.2f}"
    )

    print(
        f"Loan / Annual Income: "
        f"{analysis['loan_to_annual_income']:.2f}%"
    )

    print("\nRisk Components")
    print("-" * 50)

    risk = result["risk_components"]

    print(f"Debt Risk: {risk['debt_risk']}")
    print(
        f"Repayment Risk: "
        f"{risk['repayment_risk']}"
    )
    print(
        f"Credit Risk: "
        f"{risk['credit_risk']}"
    )
    print(
        f"Employment Risk: "
        f"{risk['employment_risk']}"
    )
    print(
        f"Loan Size Risk: "
        f"{risk['loan_size_risk']}"
    )
    print(
        f"Tenure Risk: "
        f"{risk['tenure_risk']}"
    )

    print("\nMajor Reasons")
    print("-" * 50)

    for reason in result["reasons"]:
        print("•", reason)


print("\n")
print("=" * 50)
print("              ANALYSIS COMPLETE")
print("=" * 50)