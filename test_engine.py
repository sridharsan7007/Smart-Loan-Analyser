from loan_engine import LoanApplicant, LoanAnalyzer


analyzer = LoanAnalyzer()


def print_result(title, applicant):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    result = analyzer.analyze(applicant)

    if not result["success"]:
        print("❌ VALIDATION FAILED")

        for error in result["errors"]:
            print(" -", error)

        return

    print("Applicant ID :", result["applicant_id"])
    print("Risk Score   :", result["risk_score"])
    print("Classification:", result["classification"])

    print("\nFinancial Analysis:")

    for key, value in result["financial_analysis"].items():
        print(f"{key}: {value}")

    print("\nReasons:")

    for reason in result["reasons"]:
        print("-", reason)


# ============================================================
# TEST 1: Same income, different existing EMI
# ============================================================

applicant_1 = LoanApplicant(
    "T001",
    60000,
    200000,
    5000,
    750,
    5,
    300000,
    60,
    3000
)

applicant_2 = LoanApplicant(
    "T002",
    60000,
    500000,
    25000,
    750,
    5,
    300000,
    60,
    3000
)

print_result(
    "TEST 1A - Same Income / Low Existing EMI",
    applicant_1
)

print_result(
    "TEST 1B - Same Income / High Existing EMI",
    applicant_2
)


# ============================================================
# TEST 2: High credit score + high debt
# ============================================================

high_credit_high_debt = LoanApplicant(
    "T003",
    100000,
    1500000,
    50000,
    820,
    8,
    1000000,
    60,
    10000
)

print_result(
    "TEST 2 - High Credit Score + High Debt",
    high_credit_high_debt
)


# ============================================================
# TEST 3: Low credit score + very small requested loan
# ============================================================

low_credit_small_loan = LoanApplicant(
    "T004",
    60000,
    50000,
    2000,
    580,
    5,
    20000,
    36,
    1000
)

print_result(
    "TEST 3 - Low Credit Score + Very Small Loan",
    low_credit_small_loan
)


# ============================================================
# TEST 4: Very long tenure
# ============================================================

long_tenure = LoanApplicant(
    "T005",
    70000,
    200000,
    5000,
    750,
    5,
    500000,
    240,
    3000
)

print_result(
    "TEST 4 - Very Long Loan Tenure",
    long_tenure
)


# ============================================================
# TEST 5: Missing financial information
# ============================================================

missing_income = LoanApplicant(
    "T006",
    None,
    100000,
    3000,
    720,
    4,
    300000,
    60,
    2000
)

print_result(
    "TEST 5 - Missing Monthly Income",
    missing_income
)


# ============================================================
# TEST 6: Invalid income
# ============================================================

invalid_income = LoanApplicant(
    "T007",
    -50000,
    100000,
    3000,
    720,
    4,
    300000,
    60,
    2000
)

print_result(
    "TEST 6 - Negative Income",
    invalid_income
)


# ============================================================
# TEST 7: Negative loan amount
# ============================================================

negative_loan = LoanApplicant(
    "T008",
    60000,
    100000,
    3000,
    720,
    4,
    -500000,
    60,
    2000
)

print_result(
    "TEST 7 - Negative Requested Loan",
    negative_loan
)


# ============================================================
# TEST 8: Extremely high financial commitments
# ============================================================

extreme_commitments = LoanApplicant(
    "T009",
    50000,
    500000,
    30000,
    800,
    7,
    300000,
    60,
    25000
)

print_result(
    "TEST 8 - Extremely High Financial Commitments",
    extreme_commitments
)


# ============================================================
# TEST 9: Large requested loan
# ============================================================

large_requested_loan = LoanApplicant(
    "T010",
    50000,
    100000,
    3000,
    780,
    6,
    2000000,
    60,
    2000
)

print_result(
    "TEST 9 - Very Large Requested Loan",
    large_requested_loan
)


# ============================================================
# TEST 10: Strong applicant
# ============================================================

strong_applicant = LoanApplicant(
    "T011",
    100000,
    100000,
    3000,
    820,
    10,
    300000,
    60,
    2000
)

print_result(
    "TEST 10 - Strong Applicant",
    strong_applicant
)


print("\n")
print("=" * 70)
print("ALL TEST CASES COMPLETED")
print("=" * 70)