"""
FinancePro - Personal Finance Engine

Calculates financial metrics and generates recommendations
based on spending, user profile, and risk tolerance.
"""

from typing import Dict, List, Any


EXPENSE_CATEGORIES = [
    "rent",
    "food",
    "transport",
    "shopping",
    "entertainment",
    "other_expenses",
]


def calculate_financial_metrics(
    income: float,
    expenses: Dict[str, float],
) -> Dict[str, Any]:
    """Calculate monthly financial metrics."""

    income = float(income)

    if income < 0:
        raise ValueError("Income cannot be negative.")

    normalized_expenses = {}

    for category in EXPENSE_CATEGORIES:
        amount = float(expenses.get(category, 0))

        if amount < 0:
            raise ValueError(
                f"Expense '{category}' cannot be negative."
            )

        normalized_expenses[category] = amount

    total_expenses = sum(normalized_expenses.values())
    monthly_savings = income - total_expenses

    savings_rate = (
        (monthly_savings / income) * 100
        if income > 0
        else 0.0
    )

    expense_ratio = (
        (total_expenses / income) * 100
        if income > 0
        else 0.0
    )

    category_shares = {
        category: (
            amount / total_expenses * 100
            if total_expenses > 0
            else 0.0
        )
        for category, amount in normalized_expenses.items()
    }

    return {
        "income": income,
        "expenses": normalized_expenses,
        "total_expenses": total_expenses,
        "monthly_savings": monthly_savings,
        "monthly_deficit": max(0.0, -monthly_savings),
        "savings_rate_pct": round(savings_rate, 2),
        "expense_to_income_pct": round(expense_ratio, 2),
        "annual_savings_if_unchanged": monthly_savings * 12,
        "category_shares_pct": {
            category: round(share, 2)
            for category, share in category_shares.items()
        },
    }


def generate_recommendations(
    metrics: Dict[str, Any],
    profile_type: str = "General",
    risk_profile: str = "Moderate",
) -> List[Dict[str, str]]:
    """Generate profile-aware financial recommendations."""

    recommendations = []

    income = metrics["income"]
    expenses = metrics["expenses"]
    savings = metrics["monthly_savings"]
    savings_rate = metrics["savings_rate_pct"]

    profile = profile_type.strip().lower()
    risk = risk_profile.strip().lower()

    if savings < 0:
        recommendations.append({
            "title": "Reduce your monthly deficit",
            "message": (
                f"Your expenses exceed your income by "
                f"₹{abs(savings):,.0f} per month. "
                "Review flexible expenses and prioritize essential bills."
            ),
        })

    elif savings == 0:
        recommendations.append({
            "title": "Start building monthly savings",
            "message": (
                "Your income currently matches your expenses. "
                "Identify one flexible category where you can reduce spending."
            ),
        })

    elif savings_rate < 10:
        recommendations.append({
            "title": "Improve your savings rate",
            "message": (
                f"Your savings rate is {savings_rate:.1f}%. "
                "Try setting a realistic monthly savings target."
            ),
        })

    else:
        recommendations.append({
            "title": "Maintain your savings habit",
            "message": (
                f"Your current savings rate is {savings_rate:.1f}%. "
                "Track your progress and adjust your targets as needed."
            ),
        })

    flexible_categories = [
        "shopping",
        "entertainment",
        "other_expenses",
    ]

    largest_flexible = max(
        flexible_categories,
        key=lambda category: expenses.get(category, 0),
    )

    flexible_spending = expenses.get(largest_flexible, 0)

    if flexible_spending > 0:
        possible_reduction = flexible_spending * 0.10

        recommendations.append({
            "title": f"Review {largest_flexible.replace('_', ' ')} spending",
            "message": (
                f"Consider whether you can reduce this category's "
                f"₹{flexible_spending:,.0f} monthly spending by 10%, "
                f"saving approximately ₹{possible_reduction:,.0f} per month."
            ),
        })

    profile_messages = {
        "student": (
            "Prioritize education costs, essential spending, "
            "and building an initial emergency fund."
        ),
        "working professional": (
            "Consider automating savings after essential bills "
            "and minimum debt payments."
        ),
        "family": (
            "Plan for household needs, family goals, insurance, "
            "and unexpected expenses."
        ),
        "retired": (
            "Prioritize liquidity, essential expenses, and "
            "careful management of retirement funds."
        ),
        "debt-focused": (
            "List your debts, compare interest rates, and keep "
            "making required minimum payments. Consider prioritizing "
            "costly debt while maintaining essential reserves."
        ),
        "general": (
            "Set clear financial goals and review your budget monthly."
        ),
    }

    recommendations.append({
        "title": f"{profile_type.title()} financial planning",
        "message": profile_messages.get(
            profile,
            profile_messages["general"],
        ),
    })

    risk_messages = {
        "low": (
            "You selected low risk tolerance. Prioritize understanding "
            "capital risk, liquidity, diversification, and your time horizon "
            "before choosing investments. Returns are not guaranteed."
        ),
        "moderate": (
            "You selected moderate risk tolerance. Evaluate diversification, "
            "your goals, investment horizon, and ability to absorb losses."
        ),
        "high": (
            "You selected high risk tolerance. Higher risk can mean larger "
            "losses. Check your emergency reserves, time horizon, and "
            "capacity for loss before investing."
        ),
    }

    recommendations.append({
        "title": "Investment risk considerations",
        "message": risk_messages.get(
            risk,
            risk_messages["moderate"],
        ),
    })

    return recommendations


def analyze_finances(
    income: float,
    expenses: Dict[str, float],
    profile_type: str = "General",
    risk_profile: str = "Moderate",
) -> Dict[str, Any]:
    """Run the complete finance analysis."""

    metrics = calculate_financial_metrics(income, expenses)

    recommendations = generate_recommendations(
        metrics=metrics,
        profile_type=profile_type,
        risk_profile=risk_profile,
    )

    return {
        "metrics": metrics,
        "recommendations": recommendations,
        "profile_type": profile_type,
        "risk_profile": risk_profile,
    }
