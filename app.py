import streamlit as st
import pandas as pd
import plotly.express as px

# Import custom modules
from modules.categorizer import apply_categorization
from modules.analytics import calculate_metrics, get_category_totals
from modules.insights import generate_ai_insights, answer_chat_question  # UPDATED IMPORT

st.set_page_config(page_title="Smart Expense Analyzer", layout="wide")

st.title("📊 Smart Expense & Budget Analyzer")
st.write("Analyze, filter, and chat with your financial data in real-time.")

uploaded_file = st.file_uploader("Choose your bank statement (CSV file)", type="csv")

if uploaded_file is not None:
    try:
        # 1. Read the CSV file
        df = pd.read_csv(uploaded_file)

        # 2. VALIDATION CHECK: Ensure required columns exist
        required_columns = ['Date', 'Description', 'Amount']
        # Check if all required columns are present in the uploaded file
        missing_columns = [col for col in required_columns if col not in df.columns]

        if missing_columns:
            # Show a clean error message to the user instead of crashing
            st.error(f"❌ Invalid CSV structure! Missing columns: {', '.join(missing_columns)}")
            st.info("💡 Please ensure your CSV has exactly these headers: Date, Description, Amount")
            st.stop()  # Stops Streamlit from running the rest of the script safely

        # 3. Process the data if validation passes
        df = apply_categorization(df)
        df['Date'] = pd.to_datetime(df['Date'])
        df['Month_Year'] = df['Date'].dt.strftime('%B %Y')

        st.success("File successfully loaded and categorized!")

    except Exception as e:
        # Catches completely broken files (like an image renamed to .csv)
        st.error(f"❌ Failed to parse the file: Corrupted or unreadable CSV format.")
        st.stop()

    # ==========================================
    # SIDEBAR FILTERS
    # ==========================================
    st.sidebar.header("🔍 Dashboard Filters")
    unique_months = sorted(df['Month_Year'].unique())
    month_options = ["All Months"] + list(unique_months)
    selected_month = st.sidebar.selectbox("📅 Select Month", month_options)

    unique_categories = sorted(df['Category'].unique())
    selected_categories = st.sidebar.multiselect(
        "🏷️ Select Categories", options=unique_categories, default=unique_categories
    )

    # Filter data
    filtered_df = df.copy()
    if selected_month != "All Months":
        filtered_df = filtered_df[filtered_df['Month_Year'] == selected_month]
    filtered_df = filtered_df[filtered_df['Category'].isin(selected_categories)]

    if not filtered_df.empty:
        metrics = calculate_metrics(filtered_df)
        category_data = get_category_totals(filtered_df)

        # KPI Cards
        st.markdown("---")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(label="Total Expenses", value=f"€{abs(metrics['total_spending']):.2f}")
        with col2:
            st.metric(label="Transactions", value=f"{metrics['total_transactions']}")
        with col3:
            st.metric(label="Avg per Transaction", value=f"€{abs(metrics['avg_per_transaction']):.2f}")
        with col4:
            st.metric(label="Top Category", value=f"{metrics['biggest_category']}")

        st.markdown("---")

        # MAIN LAYOUT SPLIT: Left (Visuals) | Right (AI Chat Agent)
        col_left, col_right = st.columns([1.1, 0.9])

        with col_left:
            st.subheader("🍕 Spending Share")
            fig_pie = px.pie(category_data, values='Amount', names='Category', hole=0.4,
                             color_discrete_sequence=px.colors.qualitative.Safe)
            st.plotly_chart(fig_pie, use_container_width=True)

            st.subheader("📈 Daily Spending Trend")
            daily_trend = filtered_df.groupby('Date')['Amount'].sum().reset_index()
            daily_trend['Amount'] = daily_trend['Amount'].abs()
            fig_line = px.line(daily_trend.sort_values('Date'), x='Date', y='Amount', markers=True, line_shape="spline")
            fig_line.update_traces(line_color='#FF4B4B')
            st.plotly_chart(fig_line, use_container_width=True)

        with col_right:
            st.subheader("🤖 Chat with your Expenses")
            st.write("Ask questions like: *'How much did I spend on food?'* or *'What was my most expensive item?'*")

            # Initialize chat history memory in session state if it doesn't exist
            if "chat_history" not in st.session_state:
                st.session_state.chat_history = []

            # Display past messages from chat history
            for message in st.session_state.chat_history:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            # Capture new user input from the chat bar
            if user_query := st.chat_input("Ask your data anything..."):
                # Display user message immediately
                with st.chat_message("user"):
                    st.markdown(user_query)
                # Save user message to memory
                st.session_state.chat_history.append({"role": "user", "content": user_query})

                # Fetch response from OpenAI
                with st.spinner("AI Analyst is crunching numbers..."):
                    ai_answer = answer_chat_question(user_query, metrics, category_data, filtered_df)

                # Display AI message
                with st.chat_message("assistant"):
                    st.markdown(ai_answer)
                # Save AI response to memory
                st.session_state.chat_history.append({"role": "assistant", "content": ai_answer})

        st.markdown("---")

        # Raw Data View
        st.subheader("📋 Filtered Transactions List")
        display_df = filtered_df.copy()
        display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
        st.dataframe(display_df.drop(columns=['Month_Year']), use_container_width=True)

    else:
        st.warning("No transactions match your current filter selection.")
else:
    st.info("Please upload a CSV file to get started.")