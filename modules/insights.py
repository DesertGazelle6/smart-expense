import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def generate_ai_insights(metrics, category_data):
    """
    Serializes financial data and fetches strategic spending insights from OpenAI.
    """
    # 1. Initialize the OpenAI client (it automatically looks for the OPENAI_API_KEY env variable)
    client = OpenAI()

    # 2. Serialize the category data DataFrame into a clean text format for the AI
    category_text = ""
    for index, row in category_data.iterrows():
        category_text += f"- {row['Category']}: €{row['Amount']:.2f}\n"

    # 3. Craft the prompt (Prompt Engineering)
    prompt = f"""
    You are an elite, witty personal financial advisor. Analyze the following monthly spending data and provide:
    1. A quick, brutally honest summary of their current spending habits (max 2 sentences).
    2. Two actionable, specific tips to save money based on their highest expenses.
    3. A motivational or funny closing thought.

    Data Metrics:
    - Total Amount Spent: €{abs(metrics['total_spending']):.2f}
    - Total Number of Transactions: {metrics['total_transactions']}
    - Average Cost per Transaction: €{abs(metrics['avg_per_transaction']):.2f}
    - Highest Spending Category: {metrics['biggest_category']}

    Breakdown by Category:
    {category_text}

    Keep your response structured, professional, yet engaging. Use markdown bullet points for the tips.
    """

    try:
        # 4. Make the actual API call
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful financial analytics assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        # Return the text response from the AI
        return response.choices[0].message.content

    except Exception as e:
        return f"❌ AI Insight Generation Failed: {str(e)}"

def answer_chat_question(user_question, metrics, category_data, full_df):
        """
        Answers a specific user question about their financial data using OpenAI.
        """
        client = OpenAI()

        # Format the transactions into a clean, text-based list for the AI to read
        transaction_list = ""
        for index, row in full_df.iterrows():
            # Format date cleanly
            date_str = row['Date'].strftime('%Y-%m-%d') if hasattr(row['Date'], 'strftime') else str(row['Date'])
            transaction_list += f"- {date_str} | {row['Description']} | €{row['Amount']:.2f} | Category: {row['Category']}\n"

        # Craft a prompt that gives the AI full access to the raw ledger
        system_prompt = f"""
        You are an expert AI financial data analyst. Your job is to answer user questions accurately based ONLY on the transaction data provided below.
        Be precise with numbers, calculations, and dates. Keep your answers concise, direct, and helpful.

        User Financial Summary:
        - Total Spent: €{abs(metrics['total_spending']):.2f}
        - Total Transactions: {metrics['total_transactions']}

        Complete Raw Transaction Ledger:
        {transaction_list}
        """

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_question}
                ],
                temperature=0.2  # Lower temperature means more accurate, less "creative" math
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"❌ Chat Error: {str(e)}"