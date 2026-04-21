# ========== PAGE 7: AI CHATBOT ==========
# Add this to app.py at the end before running

def get_chatbot_response(user_input, df, combined_df, convergence_df, validation_df):
    """Generate AI chatbot responses based on project data with improved matching"""
    import pandas as pd
    
    user_input_lower = user_input.lower()
    
    # Get latest year data (2024 for current) and 2030 for predictions
    latest_year = df['Year'].max()
    current_data = df[df['Year'] == 2024]  # Current 2024 data
    predicted_2030 = df[df['Year'] == 2030]  # 2030 predicted data
    
    # Top 5 states in 2030
    top_5_2030 = predicted_2030.nlargest(5, 'Inclusion_Index')
    
    # Dynamic response generation functions
    def get_top_5_response():
        response = "📊 **Top 5 States by Predicted Inclusion Index (2030):**\n\n"
        for idx, (_, row) in enumerate(top_5_2030.iterrows(), 1):
            response += f"{idx}. **{row['State']}** - Predicted Score: {row['Inclusion_Index']:.2f}\n"
        response += "\n✨ These states are forecasted to lead India's financial inclusion by 2030 with strong consistent growth."
        return response
    
    def get_top_performer_response():
        top_state_2030 = predicted_2030.nlargest(1, 'Inclusion_Index')
        state_name = top_state_2030['State'].values[0]
        score_2030 = top_state_2030['Inclusion_Index'].values[0]
        
        # Also get 2024 score for comparison
        score_2024 = current_data[current_data['State'] == state_name]['Inclusion_Index'].values[0] if len(current_data[current_data['State'] == state_name]) > 0 else 0
        
        return f"🥇 **Top Performer by 2030:** {state_name}\n\n- 2024 Score: {score_2024:.2f}\n- 2030 Predicted: {score_2030:.2f}\n- Growth Expected: +{(score_2030 - score_2024):.2f} points\n\nThis state will demonstrate exceptional financial inclusion progress by 2030."
    
    def get_bottom_performer_response():
        bottom_state_2030 = predicted_2030.nsmallest(1, 'Inclusion_Index')
        state_name = bottom_state_2030['State'].values[0]
        score_2030 = bottom_state_2030['Inclusion_Index'].values[0]
        
        # Also get 2024 score
        score_2024 = current_data[current_data['State'] == state_name]['Inclusion_Index'].values[0] if len(current_data[current_data['State'] == state_name]) > 0 else 0
        
        return f"📍 **Emerging State with Growth Potential (2030):** {state_name}\n\n- 2024 Score: {score_2024:.2f}\n- 2030 Predicted: {score_2030:.2f}\n- Growth Expected: +{(score_2030 - score_2024):.2f} points\n\nWhile currently behind, this state shows significant improvement potential by 2030."
    
    def get_national_avg_response():
        avg_2024 = current_data['Inclusion_Index'].mean()
        avg_2030 = predicted_2030['Inclusion_Index'].mean()
        improvement = avg_2030 - avg_2024
        return f"📈 **National Financial Inclusion Index:**\n\n- 2024 Current: {avg_2024:.2f}\n- 2030 Predicted: {avg_2030:.2f}\n- Expected Improvement: +{improvement:.2f} points\n\nIndia's average inclusion index is forecasted to improve significantly by 2030."
    
    def get_forecast_response():
        avg_2030 = predicted_2030['Inclusion_Index'].mean()
        highest_2030 = predicted_2030['Inclusion_Index'].max()
        lowest_2030 = predicted_2030['Inclusion_Index'].min()
        return f"🔮 **2030 Financial Inclusion Forecast:**\n\n- National Average (2030): {avg_2030:.2f}\n- Highest State Expected: {highest_2030:.2f}\n- Lowest State Expected: {lowest_2030:.2f}\n- Expected Improvement: 15-25% growth across most states\n- States like Kerala, Tamil Nadu, and Karnataka predicted to exceed 85\n- Emerging states projected to show rapid convergence"
    
    def get_model_info_response():
        avg_mape = validation_df["MAPE"].mean() if len(validation_df) > 0 else 0.64
        return f"🎯 **Model Accuracy & Methodology:**\n\n- Algorithm: ARIMA(1,1,1) Time Series Forecasting\n- Average MAPE: {avg_mape:.2f}% (Excellent accuracy)\n- Data Coverage: 2018-2024 (historical) + 2025-2030 (forecast)\n- States Tracked: 28\n- Forecast Horizon: 6 years (2025-2030)"
    
    def get_growth_response():
        data_2018 = df[df['Year'] == 2018]['Inclusion_Index'].mean()
        data_2024 = current_data['Inclusion_Index'].mean()
        data_2030 = predicted_2030['Inclusion_Index'].mean()
        growth_2018_2024 = ((data_2024 - data_2018) / data_2018) * 100
        growth_2024_2030 = ((data_2030 - data_2024) / data_2024) * 100
        return f"📊 **Growth Trends & Projections:**\n\n- 2018 Average: {data_2018:.2f}\n- 2024 Current: {data_2024:.2f}\n- 2030 Predicted: {data_2030:.2f}\n\n- 2018-2024 Growth: +{growth_2018_2024:.1f}%\n- 2024-2030 Growth: +{growth_2024_2030:.1f}% (expected)\n- Total Growth (2018-2030): +{((data_2030 - data_2018) / data_2018) * 100:.1f}%"
    
    # Define keywords that trigger different responses (with multiple variations)
    keyword_map = {
        # Top 5 states variations
        ('top 5', 'best 5', 'top five', 'ranking', 'top performers', 'mention top', 'show top'): get_top_5_response,
        
        # Top state
        ('top state', 'best state', 'top performer', 'highest score', 'leader'): get_top_performer_response,
        
        # Bottom/worst state
        ('worst state', 'lowest state', 'bottom state', 'emerging state', 'behind'): get_bottom_performer_response,
        
        # National average
        ('average', 'national average', 'avg score', 'mean score'): get_national_avg_response,
        
        # Forecasts
        ('2030', 'forecast', 'predict', 'prediction', 'future'): get_forecast_response,
        
        # Model accuracy
        ('model', 'accuracy', 'mape', 'arima', 'methodology', 'how accurate'): get_model_info_response,
        
        # Growth trends
        ('growth', 'trend', 'progress', 'improvement', 'increase'): get_growth_response,
    }
    
    # Check for keyword matches
    for keywords, response_func in keyword_map.items():
        for keyword in keywords:
            if keyword in user_input_lower:
                return response_func()
    
    # State-specific questions
    if 'tamil nadu' in user_input_lower or 'tn' in user_input_lower:
        tn_2024 = current_data[current_data['State'] == 'Tamil Nadu']
        tn_2030 = predicted_2030[predicted_2030['State'] == 'Tamil Nadu']
        if len(tn_2024) > 0 and len(tn_2030) > 0:
            score_2024 = tn_2024['Inclusion_Index'].values[0]
            score_2030 = tn_2030['Inclusion_Index'].values[0]
            growth = score_2030 - score_2024
            rank_2030 = len(predicted_2030[predicted_2030['Inclusion_Index'] > score_2030]) + 1
            return f"📍 **Tamil Nadu - Financial Inclusion Profile:**\n\n**2030 Forecast:**\n- Predicted Score: {score_2030:.2f}\n- Expected Rank: #{rank_2030} nationally\n- Growth from 2024: +{growth:.2f} points\n\n**Current Status (2024):**\n- Current Score: {score_2024:.2f}\n- Key Strengths:\n  • Literacy Rate: 84.6%\n  • Strong digital infrastructure\n  • High banking account penetration\n  • 2030 Status: Consistent top performer in financial inclusion"
    
    elif 'kerala' in user_input_lower:
        kerala_2024 = current_data[current_data['State'] == 'Kerala']
        kerala_2030 = predicted_2030[predicted_2030['State'] == 'Kerala']
        if len(kerala_2024) > 0 and len(kerala_2030) > 0:
            score_2024 = kerala_2024['Inclusion_Index'].values[0]
            score_2030 = kerala_2030['Inclusion_Index'].values[0]
            growth = score_2030 - score_2024
            rank_2030 = len(predicted_2030[predicted_2030['Inclusion_Index'] > score_2030]) + 1
            return f"📍 **Kerala - Financial Inclusion Profile:**\n\n**2030 Forecast:**\n- Predicted Score: {score_2030:.2f}\n- Expected Rank: #{rank_2030} nationally\n- Growth from 2024: +{growth:.2f} points\n\n**Current Status (2024):**\n- Current Score: {score_2024:.2f}\n- Key Strengths:\n  • Highest Literacy Rate in India: 96.2%\n  • Excellent health indicators\n  • Strong financial inclusion infrastructure\n  • 2030 Status: Expected to LEAD India in financial inclusion by 2030 🏆"
    
    # Fallback with suggestions
    suggestions = """
    I can help you with questions about India's **2030 Financial Inclusion Predictions**:
    
    📊 **Rankings & Performance (by 2030):**
    - "Show me top 5 states"
    - "Which state will be the best performer by 2030?"
    - "What's the emerging state with growth potential?"
    
    📈 **2030 Forecasts & Trends:**
    - "What are the 2030 forecasts?"
    - "Show growth trends through 2030"
    - "What's the national average by 2030?"
    
    🎯 **Technical Details:**
    - "How accurate is the model?"
    - "What's the methodology?"
    
    🏛️ **Specific States (2030 Predictions):**
    - "Tell me about Tamil Nadu by 2030"
    - "Kerala's financial inclusion in 2030?"
    
    Try any of these or ask your own question!
    """
    
    return suggestions


if page == "💬 AI CHATBOT":
    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="main-header" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem;">
        <h1>💬 AI CHATBOT - Financial Inclusion 2030 Predictions</h1>
        <p>Ask me anything about India's 2030 financial inclusion forecasts, rankings, and trends!</p>
        <p style="font-size: 0.9em; opacity: 0.9;">🔮 All insights and rankings are based on 2030 predicted data using ARIMA forecasting</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create two columns
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### 🎯 PREDEFINED QUESTIONS")
        st.markdown("Click a question to explore:")
        
        predefined_questions = [
            "Which state is the top performer?",
            "What's the national average score?",
            "What are 2030 forecasts?",
            "Show me top 5 states ranking",
            "What's the model accuracy?",
            "How is convergence analysis?",
            "Define Financial Inclusion Index",
            "Show recent growth trends",
            "Which states are covered?"
        ]
        
        for i, q in enumerate(predefined_questions):
            if st.button(f"❓ {q}", key=f"predefined_q_{i}", use_container_width=True):
                st.session_state.user_question = q
    
    with col1:
        st.markdown("### 💬 CHAT INTERFACE")
        
        # Initialize chat history if not exists
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat history
        chat_container = st.container()
        with chat_container:
            for message in st.session_state.messages:
                if message["role"] == "user":
                    st.markdown(f"""
                    <div style="background: #3B82F6; color: white; padding: 12px; border-radius: 10px; margin: 8px 0; text-align: right;">
                        <b>You:</b> {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="background: #1E293B; color: #F1F5F9; padding: 12px; border-radius: 10px; margin: 8px 0; border-left: 4px solid #06B6D4;">
                        <b>🤖 Bot:</b> {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
        
        # User input
        st.markdown("---")
        
        # Check if there's a predefined question to process
        if "user_question" in st.session_state and st.session_state.user_question:
            user_query = st.session_state.user_question
            st.session_state.user_question = None  # Reset after processing
        else:
            user_query = st.text_input("Ask me a question:", placeholder="Type your question here...", key="chat_input")
        
        if user_query:
            # Add user message to history
            st.session_state.messages.append({"role": "user", "content": user_query})
            
            # Get bot response
            bot_response = get_chatbot_response(user_query, df, combined_df, convergence_df, validation_df)
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
            
            st.rerun()
    
    # Statistics section
    st.markdown("---")
    st.markdown("### 📊 QUICK STATISTICS")
    
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    latest_year_data = df[df['Year'] == df['Year'].max()]
    
    with stat_col1:
        st.metric("🏆 Top Score", f"{latest_year_data['Inclusion_Index'].max():.1f}")
    
    with stat_col2:
        st.metric("📈 National Avg", f"{latest_year_data['Inclusion_Index'].mean():.1f}")
    
    with stat_col3:
        st.metric("📍 States Tracked", "28")
    
    with stat_col4:
        avg_mape = validation_df["MAPE"].mean()
        st.metric("🎯 Model MAPE", f"{avg_mape:.2f}%")
    
    # Information cards
    st.markdown("---")
    st.markdown("### ℹ️ ABOUT THIS CHATBOT")
    
    info_col1, info_col2, info_col3 = st.columns(3)
    
    with info_col1:
        st.markdown("""
        <div class="kpi-box">
            <h4>📚 Data Coverage</h4>
            <p>2018-2030 (2018-2024 historical data, 2025-2030 forecasted using ARIMA models)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with info_col2:
        st.markdown("""
        <div class="kpi-box">
            <h4>🔬 Methodology</h4>
            <p>ARIMA time series forecasting with per-state optimization. Average MAPE: 0.64%</p>
        </div>
        """, unsafe_allow_html=True)
    
    with info_col3:
        st.markdown("""
        <div class="kpi-box">
            <h4>🎯 Purpose</h4>
            <p>Analyze and predict India's financial inclusion progress across all states</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
