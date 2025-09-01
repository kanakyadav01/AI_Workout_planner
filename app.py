import streamlit as st
import pandas as pd
import json
from datetime import datetime
from workout_generator import WorkoutGenerator
import os

# Page configuration
st.set_page_config(
    page_title="AI Workout Planner",
    page_icon="💪",
    layout="wide"
)

def main():
    st.title("🤖 AI Personalized Workout Planner")
    st.markdown("*Powered by AI*")
    st.markdown("---")
    
    # Initialize workout generator
    generator = WorkoutGenerator()
    
    # Show AI status
    if generator.use_ai:
        st.success("🧠 AI Mode is active for intelligent workout generation")
    else:
        st.warning("⚠️ Fallback Mode: Add your API key to `.env` file for full AI features")
    
    # Sidebar for user inputs
    with st.sidebar:
        st.header("🎯 Your Fitness Profile")
        
        # Basic Information
        age = st.number_input("Age", min_value=13, max_value=100, value=25)
        weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70)
        height = st.number_input("Height (cm)", min_value=120, max_value=220, value=170)
        
        # Fitness Level
        fitness_level = st.select_slider(
            "Fitness Level",
            options=["Beginner", "Intermediate", "Advanced"],
            value="Intermediate"
        )
        
        # Goals
        goals = st.multiselect(
            "Fitness Goals",
            ["Weight Loss", "Muscle Building", "Strength", "Endurance", "Flexibility", "General Fitness","Weight Gain"],
            default=["General Fitness"]
        )
        
        # Workout Preferences
        workout_duration = st.selectbox(
            "Preferred Workout Duration",
            ["15-30 minutes", "30-45 minutes", "45-60 minutes", "60+ minutes"]
        )
        
        workout_frequency = st.selectbox(
            "Workout Frequency per Week",
            ["2-3 times", "3-4 times", "4-5 times", "5+ times"]
        )
        
        equipment = st.multiselect(
            "Available Equipment",
            ["No Equipment", "Dumbbells", "Resistance Bands", "Pull-up Bar", "Gym Access"],
            default=["No Equipment"]
        )
        
        # Physical Limitations
        limitations = st.text_area(
            "Any injuries or physical limitations?",
            placeholder="e.g., knee injury, back pain, etc."
        )
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🎯 Generate Your Workout")
        
        if st.button("🤖 Generate AI Workout Plan", type="primary"):
            with st.spinner("AI is analyzing your profile and creating your personalized workout..."):
                user_profile = {
                    "age": age,
                    "weight": weight,
                    "height": height,
                    "fitness_level": fitness_level,
                    "goals": goals,
                    "workout_duration": workout_duration,
                    "workout_frequency": workout_frequency,
                    "equipment": equipment,
                    "limitations": limitations
                }
                
                workout_plan = generator.generate_workout(user_profile)
                
                if workout_plan:
                    st.session_state.current_workout = workout_plan
                    if generator.use_ai:
                        st.success("✅ AI workout generated successfully!")
                    else:
                        st.success("✅ Workout generated successfully using intelligent algorithms!")
                else:
                    st.error("❌ Failed to generate workout. Please try again.")
        
        # Display generated workout
        if hasattr(st.session_state, 'current_workout') and st.session_state.current_workout:
            display_workout(st.session_state.current_workout)
    
    with col2:
        st.header("📊 Your Stats")
        
        # Calculate BMI
        if height > 0 and weight > 0:
            bmi = weight / ((height/100) ** 2)
            st.metric("BMI", f"{bmi:.1f}")
            
            if bmi < 18.5:
                bmi_category = "Underweight"
                color = "blue"
            elif bmi < 25:
                bmi_category = "Normal"
                color = "green"
            elif bmi < 30:
                bmi_category = "Overweight"
                color = "orange"
            else:
                bmi_category = "Obese"
                color = "red"
            
            st.markdown(f"**Category:** :{color}[{bmi_category}]")
        
        st.markdown("---")
        
        # Workout History
        st.subheader("📅 Recent Workouts")
        if 'workout_history' not in st.session_state:
            st.session_state.workout_history = []
        
        if st.session_state.workout_history:
            for i, workout in enumerate(st.session_state.workout_history[-5:]):
                st.write(f"**{workout['date']}**")
                st.write(f"Duration: {workout['duration']}")
                st.write("---")
        else:
            st.info("No workout history yet. Generate your first workout!")

def display_workout(workout_plan):
    st.header("🤖 Your AI-Personalized Workout Plan")
    
    # AI Notes section
    if "ai_notes" in workout_plan and workout_plan["ai_notes"]:
        st.info(f"💡 **AI Insights:** {workout_plan['ai_notes']}")
        st.markdown("---")
    
    # Workout Overview
    st.subheader("📋 Workout Overview")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Duration", workout_plan.get("estimated_duration", "30-45 min"))
    with col2:
        st.metric("Exercises", len(workout_plan.get("exercises", [])))
    with col3:
        st.metric("Difficulty", workout_plan.get("difficulty", "Moderate"))
    
    # Warm-up
    if "warm_up" in workout_plan:
        st.subheader("🔥 Warm-up (5-10 minutes)")
        for exercise in workout_plan["warm_up"]:
            st.write(f"• **{exercise['name']}**: {exercise['description']}")
    
    # Main Exercises
    st.subheader("💪 Main Workout")
    exercises = workout_plan.get("exercises", [])
    
    for i, exercise in enumerate(exercises, 1):
        with st.expander(f"Exercise {i}: {exercise['name']}", expanded=True):
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.write(f"**Instructions:** {exercise.get('instructions', 'No instructions provided')}")
                st.write(f"**Target Muscles:** {exercise.get('target_muscles', 'Various')}")
                
                if exercise.get('tips'):
                    st.write(f"**Tips:** {exercise['tips']}")
            
            with col2:
                st.write(f"**Sets:** {exercise.get('sets', 3)}")
                st.write(f"**Reps:** {exercise.get('reps', '10-12')}")
                if exercise.get('rest'):
                    st.write(f"**Rest:** {exercise['rest']}")
                
                # Checkbox to mark as completed
                completed = st.checkbox(f"Completed", key=f"exercise_{i}")
    
    # Cool-down
    if "cool_down" in workout_plan:
        st.subheader("🧘‍♂️ Cool-down (5-10 minutes)")
        for exercise in workout_plan["cool_down"]:
            st.write(f"• **{exercise['name']}**: {exercise['description']}")
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💾 Save Workout"):
            save_workout_to_history(workout_plan)
            st.success("Workout saved to history!")
    
    with col2:
        if st.button("🔄 Generate New Workout"):
            if 'current_workout' in st.session_state:
                del st.session_state.current_workout
            st.rerun()
    
    with col3:
        workout_json = json.dumps(workout_plan, indent=2)
        st.download_button(
            "📥 Download Workout",
            workout_json,
            file_name=f"workout_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
            mime="application/json"
        )

def save_workout_to_history(workout_plan):
    if 'workout_history' not in st.session_state:
        st.session_state.workout_history = []
    
    workout_record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "duration": workout_plan.get("estimated_duration", "30-45 min"),
        "exercises": len(workout_plan.get("exercises", [])),
        "workout": workout_plan
    }
    
    st.session_state.workout_history.append(workout_record)
    
    # Keep only last 20 workouts
    if len(st.session_state.workout_history) > 20:
        st.session_state.workout_history = st.session_state.workout_history[-20:]

if __name__ == "__main__":
    main()
