import os

from dotenv import load_dotenv
from google import genai



BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

load_dotenv(
    os.path.join(BASE_DIR, ".env")
)



api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file."
    )

client = genai.Client(
    api_key=api_key
)




def get_financial_guidance(
    savings,
    health_score,
    risk_profile
):

    prompt = f"""
You are a personal finance assistant.

Analyze these details:

Predicted Monthly Savings: ₹{savings:.2f}
Financial Health Score: {health_score}/100
Risk Profile: {risk_profile}

Generate exactly 5 concise financial guidance points.

Requirements:
- Return ONLY 5 bullet points.
- Each point must be short, preferably one sentence.
- Maximum 20 words per point.
- Use simple English.
- Do not use headings.
- Do not use paragraphs.
- Do not repeat information.
- Focus on practical financial actions.
- Cover savings, budgeting, emergency fund, spending control,
  and investment considerations.
- Do not guarantee returns or profits.
- Do not provide highly specific investment allocations.

Example format:

• Maintain a consistent monthly savings habit.
• Review expenses regularly and reduce unnecessary spending.
• Keep an emergency fund for unexpected expenses.
• Track shopping and entertainment expenses carefully.
• Consider investment options that match your risk profile.
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        if response.text:

            return response.text.strip()

        return get_fallback_guidance(
            risk_profile
        )

    except Exception as e:

        print("Gemini error:", e)

        return get_fallback_guidance(
            risk_profile
        )


# =========================================================
# FALLBACK GUIDANCE
# =========================================================

def get_fallback_guidance(risk_profile):

    return f"""
• Maintain a consistent monthly savings habit.
• Review your expenses regularly and reduce unnecessary spending.
• Keep an emergency fund for unexpected expenses.
• Track shopping and entertainment expenses carefully.
• Consider investment options that match your {risk_profile.lower()} risk profile.
""".strip()




if __name__ == "__main__":

    savings = 15087.74
    health_score = 100
    risk_profile = "Moderate"

    guidance = get_financial_guidance(
        savings,
        health_score,
        risk_profile
    )

    print("================================")
    print("   PERSONALIZED GUIDANCE")
    print("================================")
    print(guidance)
    print("================================")