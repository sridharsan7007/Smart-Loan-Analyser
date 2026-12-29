"""
Smart Loan Eligibility & Risk Analyzer
Core financial calculations and risk assessment engine.
"""

from dataclasses import dataclass


# ============================================================
# APPLICANT DATA
# ============================================================

@dataclass
class LoanApplicant:
    applicant_id: str
    monthly_income: float
    existing_loan_amount: float
    existing_emi: float
    credit_score: int
    employment_experience: float
    requested_loan_amount: float
    requested_tenure: int
    other_monthly_commitments: float


# ============================================================
# LOAN ANALYZER
# ============================================================

class LoanAnalyzer:

    # Annual interest rate used for EMI calculation
    ANNUAL_INTEREST_RATE = 12.0

    # Maximum recommended percentage of income
    # that can go toward total monthly obligations
    MAX_OBLIGATION_RATIO = 0.40

    # ========================================================
    # VALIDATION
    # ========================================================

    def validate(self, applicant):

        errors = []

        # ----------------------------------------------------
        # Applicant ID
        # ----------------------------------------------------

        if applicant.applicant_id is None or str(
            applicant.applicant_id
        ).strip() == "":

            errors.append(
                "Applicant ID is missing."
            )

        # ----------------------------------------------------
        # Monthly Income
        # ----------------------------------------------------

        if applicant.monthly_income is None:

            errors.append(
                "Monthly income is missing."
            )

        elif not isinstance(
            applicant.monthly_income,
            (int, float)
        ):

            errors.append(
                "Monthly income must be numeric."
            )

        elif applicant.monthly_income <= 0:

            errors.append(
                "Monthly income must be greater than zero."
            )

        # ----------------------------------------------------
        # Existing Loan Amount
        # ----------------------------------------------------

        if applicant.existing_loan_amount is None:

            errors.append(
                "Existing loan amount is missing."
            )

        elif not isinstance(
            applicant.existing_loan_amount,
            (int, float)
        ):

            errors.append(
                "Existing loan amount must be numeric."
            )

        elif applicant.existing_loan_amount < 0:

            errors.append(
                "Existing loan amount cannot be negative."
            )

        # ----------------------------------------------------
        # Existing EMI
        # ----------------------------------------------------

        if applicant.existing_emi is None:

            errors.append(
                "Existing EMI is missing."
            )

        elif not isinstance(
            applicant.existing_emi,
            (int, float)
        ):

            errors.append(
                "Existing EMI must be numeric."
            )

        elif applicant.existing_emi < 0:

            errors.append(
                "Existing EMI cannot be negative."
            )

        # ----------------------------------------------------
        # Credit Score
        # ----------------------------------------------------

        if applicant.credit_score is None:

            errors.append(
                "Credit score is missing."
            )

        elif not isinstance(
            applicant.credit_score,
            (int, float)
        ):

            errors.append(
                "Credit score must be numeric."
            )

        elif not 300 <= applicant.credit_score <= 900:

            errors.append(
                "Credit score must be between 300 and 900."
            )

        # ----------------------------------------------------
        # Employment Experience
        # ----------------------------------------------------

        if applicant.employment_experience is None:

            errors.append(
                "Employment experience is missing."
            )

        elif not isinstance(
            applicant.employment_experience,
            (int, float)
        ):

            errors.append(
                "Employment experience must be numeric."
            )

        elif applicant.employment_experience < 0:

            errors.append(
                "Employment experience cannot be negative."
            )

        # ----------------------------------------------------
        # Requested Loan Amount
        # ----------------------------------------------------

        if applicant.requested_loan_amount is None:

            errors.append(
                "Requested loan amount is missing."
            )

        elif not isinstance(
            applicant.requested_loan_amount,
            (int, float)
        ):

            errors.append(
                "Requested loan amount must be numeric."
            )

        elif applicant.requested_loan_amount <= 0:

            errors.append(
                "Requested loan amount must be greater than zero."
            )

        # ----------------------------------------------------
        # Requested Tenure
        # ----------------------------------------------------

        if applicant.requested_tenure is None:

            errors.append(
                "Requested tenure is missing."
            )

        elif not isinstance(
            applicant.requested_tenure,
            (int, float)
        ):

            errors.append(
                "Requested tenure must be numeric."
            )

        elif applicant.requested_tenure <= 0:

            errors.append(
                "Requested tenure must be greater than zero."
            )

        # ----------------------------------------------------
        # Other Monthly Commitments
        # ----------------------------------------------------

        if applicant.other_monthly_commitments is None:

            errors.append(
                "Other monthly financial commitments "
                "are missing."
            )

        elif not isinstance(
            applicant.other_monthly_commitments,
            (int, float)
        ):

            errors.append(
                "Other monthly financial commitments "
                "must be numeric."
            )

        elif applicant.other_monthly_commitments < 0:

            errors.append(
                "Other monthly financial commitments "
                "cannot be negative."
            )

        return errors

    # ========================================================
    # EMI CALCULATION
    # ========================================================

    def calculate_emi(
        self,
        principal,
        tenure_months
    ):

        if principal <= 0:
            return 0.0

        monthly_rate = (
            self.ANNUAL_INTEREST_RATE / 12 / 100
        )

        emi = (
            principal
            * monthly_rate
            * (1 + monthly_rate) ** tenure_months
            / (
                (1 + monthly_rate) ** tenure_months
                - 1
            )
        )

        return round(emi, 2)

    # ========================================================
    # MAXIMUM AFFORDABLE LOAN
    # ========================================================

    def calculate_max_affordable_loan(
        self,
        monthly_income,
        existing_obligations,
        tenure_months
    ):

        """
        Calculate maximum additional loan that can be
        supported while keeping total obligations within
        MAX_OBLIGATION_RATIO of monthly income.
        """

        maximum_total_obligations = (
            monthly_income
            * self.MAX_OBLIGATION_RATIO
        )

        affordable_new_emi = (
            maximum_total_obligations
            - existing_obligations
        )

        if affordable_new_emi <= 0:
            return 0.0

        monthly_rate = (
            self.ANNUAL_INTEREST_RATE / 12 / 100
        )

        max_loan = (
            affordable_new_emi
            * (
                (1 + monthly_rate) ** tenure_months
                - 1
            )
            / (
                monthly_rate
                * (1 + monthly_rate) ** tenure_months
            )
        )

        return round(max_loan, 2)

    # ========================================================
    # MAIN ANALYSIS
    # ========================================================

    def analyze(self, applicant):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        errors = self.validate(applicant)

        if errors:

            return {
                "success": False,
                "applicant_id": applicant.applicant_id,
                "errors": errors
            }

        # ====================================================
        # EXISTING OBLIGATIONS
        # ====================================================

        existing_obligations = (
            applicant.existing_emi
            + applicant.other_monthly_commitments
        )

        # ====================================================
        # REQUESTED EMI
        # ====================================================

        requested_emi = self.calculate_emi(
            applicant.requested_loan_amount,
            applicant.requested_tenure
        )

        # ====================================================
        # TOTAL MONTHLY OBLIGATIONS
        # ====================================================

        total_monthly_obligations = (
            existing_obligations
            + requested_emi
        )

        # ====================================================
        # MAXIMUM AFFORDABLE LOAN
        # ====================================================

        maximum_affordable_loan = (
            self.calculate_max_affordable_loan(
                applicant.monthly_income,
                existing_obligations,
                applicant.requested_tenure
            )
        )

        # ====================================================
        # CURRENT OBLIGATION RATIO
        # ====================================================

        current_obligation_ratio = (
            existing_obligations
            / applicant.monthly_income
        ) * 100

        # ====================================================
        # FUTURE OBLIGATION RATIO
        # ====================================================

        future_obligation_ratio = (
            total_monthly_obligations
            / applicant.monthly_income
        ) * 100

        # ====================================================
        # REPAYMENT CAPACITY
        # ====================================================

        repayment_capacity = (
            applicant.monthly_income
            - total_monthly_obligations
        )

        # ====================================================
        # ANNUAL INCOME
        # ====================================================

        annual_income = (
            applicant.monthly_income * 12
        )

        # ====================================================
        # LOAN TO ANNUAL INCOME
        # ====================================================

        loan_to_annual_income = (
            applicant.requested_loan_amount
            / annual_income
        ) * 100

        # ====================================================
        # AFFORDABILITY
        # ====================================================

        if applicant.requested_loan_amount <= maximum_affordable_loan:

            affordability_status = "AFFORDABLE"

            affordability_message = (
                "Requested loan is within the "
                "affordable limit."
            )

            affordability_gap = 0.0

        else:

            affordability_status = "NOT AFFORDABLE"

            affordability_gap = (
                applicant.requested_loan_amount
                - maximum_affordable_loan
            )

            affordability_message = (
                "Requested loan exceeds the "
                f"affordable limit by "
                f"₹{affordability_gap:,.2f}."
            )

        # ====================================================
        # INDIVIDUAL RISK COMPONENTS
        # ====================================================

        debt_risk = self._debt_risk(
            future_obligation_ratio
        )

        credit_risk = self._credit_risk(
            applicant.credit_score
        )

        employment_risk = self._employment_risk(
            applicant.employment_experience
        )

        repayment_risk = self._repayment_risk(
            repayment_capacity,
            applicant.monthly_income
        )

        loan_size_risk = self._loan_size_risk(
            loan_to_annual_income
        )

        tenure_risk = self._tenure_risk(
            applicant.requested_tenure
        )

        # ====================================================
        # OVERALL RISK SCORE
        # ====================================================

        risk_score = (

            debt_risk * 0.30

            + repayment_risk * 0.25

            + credit_risk * 0.15

            + employment_risk * 0.10

            + loan_size_risk * 0.10

            + tenure_risk * 0.10
        )

        risk_score = round(
            min(
                max(
                    risk_score,
                    0
                ),
                100
            ),
            2
        )

        # ====================================================
        # RISK CLASSIFICATION
        # ====================================================

        if risk_score <= 30:

            classification = "Low Risk"

        elif risk_score <= 55:

            classification = "Medium Risk"

        else:

            classification = "High Risk"

        # ====================================================
        # RECOMMENDATION
        # ====================================================

        # Affordability is an important decision factor.
        # A low risk score alone should not approve a loan
        # that exceeds the calculated affordable limit.

        if classification == "High Risk":

            recommendation = "REJECT"

            decision_reason = (
                "High overall repayment risk."
            )

        elif affordability_status == "NOT AFFORDABLE":

            recommendation = "REVIEW"

            decision_reason = (
                "Requested loan exceeds the "
                "calculated affordable limit."
            )

        elif classification == "Medium Risk":

            recommendation = "REVIEW"

            decision_reason = (
                "Moderate financial risk requires "
                "additional review."
            )

        else:

            recommendation = "APPROVE"

            decision_reason = (
                "Loan is affordable and the applicant "
                "has low overall risk."
            )

        # ====================================================
        # SUGGESTED MAXIMUM LOAN
        # ====================================================

        suggested_loan_amount = min(
            applicant.requested_loan_amount,
            maximum_affordable_loan
        )

        # ====================================================
        # SUGGESTED EMI
        # ====================================================

        suggested_emi = self.calculate_emi(
            suggested_loan_amount,
            applicant.requested_tenure
        )

        # ====================================================
        # GENERATE REASONS
        # ====================================================

        reasons = self._generate_reasons(

            applicant,

            future_obligation_ratio,

            repayment_capacity,

            loan_to_annual_income,

            risk_score,

            affordability_status
        )

        # ====================================================
        # FINAL RESULT
        # ====================================================

        return {

            "success": True,

            "applicant_id":
                applicant.applicant_id,

            "recommendation":
                recommendation,

            "decision_reason":
                decision_reason,

            "affordability_status":
                affordability_status,

            "affordability_message":
                affordability_message,

            "financial_analysis": {

                "existing_obligations":
                    round(
                        existing_obligations,
                        2
                    ),

                "requested_emi":
                    requested_emi,

                "total_monthly_obligations":
                    round(
                        total_monthly_obligations,
                        2
                    ),

                "current_obligation_ratio":
                    round(
                        current_obligation_ratio,
                        2
                    ),

                "future_obligation_ratio":
                    round(
                        future_obligation_ratio,
                        2
                    ),

                "repayment_capacity":
                    round(
                        repayment_capacity,
                        2
                    ),

                "loan_to_annual_income":
                    round(
                        loan_to_annual_income,
                        2
                    ),

                "maximum_affordable_loan":
                    maximum_affordable_loan,

                "affordability_gap":
                    round(
                        affordability_gap,
                        2
                    ),

                "suggested_loan_amount":
                    round(
                        suggested_loan_amount,
                        2
                    ),

                "suggested_emi":
                    suggested_emi
            },

            "risk_components": {

                "debt_risk":
                    round(
                        debt_risk,
                        2
                    ),

                "repayment_risk":
                    round(
                        repayment_risk,
                        2
                    ),

                "credit_risk":
                    round(
                        credit_risk,
                        2
                    ),

                "employment_risk":
                    round(
                        employment_risk,
                        2
                    ),

                "loan_size_risk":
                    round(
                        loan_size_risk,
                        2
                    ),

                "tenure_risk":
                    round(
                        tenure_risk,
                        2
                    )
            },

            "risk_score":
                risk_score,

            "classification":
                classification,

            "reasons":
                reasons
        }

    # ========================================================
    # DEBT RISK
    # ========================================================

    def _debt_risk(self, ratio):

        if ratio <= 30:
            return 5

        elif ratio <= 40:
            return 25

        elif ratio <= 50:
            return 50

        elif ratio <= 60:
            return 75

        else:
            return 100

    # ========================================================
    # CREDIT RISK
    # ========================================================

    def _credit_risk(self, score):

        if score >= 750:
            return 10

        elif score >= 700:
            return 25

        elif score >= 650:
            return 50

        elif score >= 600:
            return 75

        else:
            return 100

    # ========================================================
    # EMPLOYMENT RISK
    # ========================================================

    def _employment_risk(self, experience):

        if experience >= 5:
            return 10

        elif experience >= 3:
            return 30

        elif experience >= 1:
            return 60

        else:
            return 90

    # ========================================================
    # REPAYMENT RISK
    # ========================================================

    def _repayment_risk(
        self,
        capacity,
        income
    ):

        ratio = capacity / income

        if ratio >= 0.50:
            return 5

        elif ratio >= 0.30:
            return 25

        elif ratio >= 0.20:
            return 50

        elif ratio >= 0.10:
            return 75

        else:
            return 100

    # ========================================================
    # LOAN SIZE RISK
    # ========================================================

    def _loan_size_risk(self, loan_ratio):

        if loan_ratio <= 50:
            return 5

        elif loan_ratio <= 100:
            return 25

        elif loan_ratio <= 200:
            return 60

        elif loan_ratio <= 300:
            return 80

        else:
            return 100

    # ========================================================
    # TENURE RISK
    # ========================================================

    def _tenure_risk(self, tenure):

        if tenure <= 60:
            return 10

        elif tenure <= 120:
            return 30

        elif tenure <= 180:
            return 60

        else:
            return 85

    # ========================================================
    # REASONS / EXPLANATION
    # ========================================================

    def _generate_reasons(
        self,
        applicant,
        obligation_ratio,
        repayment_capacity,
        loan_ratio,
        risk_score,
        affordability_status
    ):

        reasons = []

        # ----------------------------------------------------
        # DEBT
        # ----------------------------------------------------

        if obligation_ratio > 60:

            reasons.append(
                "Extremely high monthly financial "
                "obligations relative to income."
            )

        elif obligation_ratio > 50:

            reasons.append(
                "Very high monthly financial "
                "obligations relative to income."
            )

        elif obligation_ratio > 40:

            reasons.append(
                "High monthly financial obligations "
                "relative to income."
            )

        elif obligation_ratio > 30:

            reasons.append(
                "Moderate monthly financial obligations "
                "relative to income."
            )

        else:

            reasons.append(
                "Monthly financial obligations are "
                "within a manageable range."
            )

        # ----------------------------------------------------
        # REPAYMENT CAPACITY
        # ----------------------------------------------------

        if repayment_capacity <= 0:

            reasons.append(
                "Repayment capacity is insufficient."
            )

        elif repayment_capacity < (
            applicant.monthly_income * 0.20
        ):

            reasons.append(
                "Limited income remains after monthly "
                "financial obligations."
            )

        elif repayment_capacity >= (
            applicant.monthly_income * 0.50
        ):

            reasons.append(
                "Strong repayment capacity remains "
                "after financial obligations."
            )

        else:

            reasons.append(
                "Adequate income remains after "
                "monthly financial obligations."
            )

        # ----------------------------------------------------
        # CREDIT SCORE
        # ----------------------------------------------------

        if applicant.credit_score >= 750:

            reasons.append(
                "Strong credit score reduces "
                "credit-related risk."
            )

        elif applicant.credit_score >= 650:

            reasons.append(
                "Average credit score creates "
                "moderate credit risk."
            )

        else:

            reasons.append(
                "Low credit score increases "
                "credit-related risk."
            )

        # ----------------------------------------------------
        # EMPLOYMENT
        # ----------------------------------------------------

        if applicant.employment_experience >= 5:

            reasons.append(
                "Long employment experience indicates "
                "good employment stability."
            )

        elif applicant.employment_experience < 2:

            reasons.append(
                "Limited employment experience indicates "
                "lower employment stability."
            )

        else:

            reasons.append(
                "Employment experience indicates "
                "moderate employment stability."
            )

        # ----------------------------------------------------
        # LOAN SIZE
        # ----------------------------------------------------

        if loan_ratio > 200:

            reasons.append(
                "Requested loan amount is very large "
                "compared with annual income."
            )

        elif loan_ratio > 100:

            reasons.append(
                "Requested loan amount is high "
                "compared with annual income."
            )

        else:

            reasons.append(
                "Requested loan amount is reasonable "
                "compared with annual income."
            )

        # ----------------------------------------------------
        # AFFORDABILITY
        # ----------------------------------------------------

        if affordability_status == "AFFORDABLE":

            reasons.append(
                "Requested loan is within the "
                "calculated affordable limit."
            )

        else:

            reasons.append(
                "Requested loan exceeds the "
                "calculated affordable limit."
            )

        # ----------------------------------------------------
        # TENURE
        # ----------------------------------------------------

        if applicant.requested_tenure > 180:

            reasons.append(
                "Very long loan tenure increases "
                "long-term repayment risk."
            )

        elif applicant.requested_tenure > 120:

            reasons.append(
                "Long loan tenure increases "
                "long-term financial exposure."
            )

        # ----------------------------------------------------
        # HIGH CREDIT + HIGH DEBT
        # ----------------------------------------------------

        if (
            applicant.credit_score >= 750
            and obligation_ratio > 50
        ):

            reasons.append(
                "Despite the strong credit score, high "
                "debt obligations significantly increase "
                "overall risk."
            )

        # ----------------------------------------------------
        # EXTREMELY HIGH COMMITMENTS
        # ----------------------------------------------------

        if (
            applicant.existing_emi
            + applicant.other_monthly_commitments
            > applicant.monthly_income * 0.60
        ):

            reasons.append(
                "Existing financial commitments are "
                "extremely high relative to income."
            )

        # ----------------------------------------------------
        # FINAL RISK EXPLANATION
        # ----------------------------------------------------

        if risk_score > 55:

            reasons.append(
                "Multiple financial risk factors indicate "
                "a high overall repayment risk."
            )

        elif risk_score > 30:

            reasons.append(
                "The applicant has a combination of "
                "moderate financial risk factors."
            )

        else:

            reasons.append(
                "Overall financial indicators suggest "
                "a relatively low repayment risk."
            )

        return reasons


# ============================================================
# BASIC MANUAL TEST
# ============================================================

if __name__ == "__main__":

    applicant = LoanApplicant(

        applicant_id="A001",

        monthly_income=60000,

        existing_loan_amount=200000,

        existing_emi=8000,

        credit_score=780,

        employment_experience=6,

        requested_loan_amount=500000,

        requested_tenure=60,

        other_monthly_commitments=3000
    )

    analyzer = LoanAnalyzer()

    result = analyzer.analyze(applicant)

    print("\n========================================")
    print("SMART LOAN RISK ANALYZER")
    print("========================================")

    if result["success"]:

        print(
            f"Applicant ID     : "
            f"{result['applicant_id']}"
        )

        print(
            f"Risk Score       : "
            f"{result['risk_score']}/100"
        )

        print(
            f"Classification   : "
            f"{result['classification']}"
        )

        print(
            f"Recommendation   : "
            f"{result['recommendation']}"
        )

        print(
            f"Decision Reason  : "
            f"{result['decision_reason']}"
        )

        print(
            f"Affordability    : "
            f"{result['affordability_status']}"
        )

        print(
            f"Affordability Info: "
            f"{result['affordability_message']}"
        )

        print("\nFinancial Analysis")
        print("----------------------------------------")

        for key, value in result[
            "financial_analysis"
        ].items():

            print(
                f"{key}: {value}"
            )

        print("\nRisk Components")
        print("----------------------------------------")

        for key, value in result[
            "risk_components"
        ].items():

            print(
                f"{key}: {value}"
            )

        print("\nMajor Reasons")
        print("----------------------------------------")

        for reason in result["reasons"]:

            print(
                f"- {reason}"
            )

    else:

        print(
            "\nINPUT VALIDATION FAILED"
        )

        for error in result["errors"]:

            print(
                f"- {error}"
            )