# 🤖 AI Personalized Workout Planner

A web-based application that generates personalized workout plans using **Google Gemini AI**, built with Streamlit.

## ✨ AI-Powered Features

- 🧠 **Google Gemini AI Integration**: Advanced workout generation using state-of-the-art AI
- 🎯 **Dynamic Personalization**: AI analyzes your complete fitness profile for unique recommendations
- 💡 **Intelligent Adaptations**: AI considers your limitations and preferences for safe, effective workouts
- 📝 **Contextual Instructions**: Detailed, personalized form tips and motivational guidance
- 🔄 **Adaptive Programming**: AI learns from your goals to create progressive workout plans

## 🚀 Core Features

- 🎯 **AI-Generated Workouts**: Custom workout plans created by Google Gemini AI
- 💪 **Multiple Fitness Goals**: Support for weight loss, muscle building, strength, endurance, and general fitness
- 🏠 **Equipment Flexibility**: Works with no equipment, dumbbells, resistance bands, or full gym access
- 📊 **Progress Tracking**: BMI calculation and workout history
- 📱 **User-Friendly Interface**: Clean, intuitive web interface
- 💾 **Save & Export**: Save workouts to history and download as JSON
- 🧠 **Dual Mode**: Full AI mode or intelligent fallback algorithms

## Quick Start

### Option 1: Full AI Mode (Recommended)
1. **Get Gemini API Key**: Follow instructions in `SETUP.md`
2. **Configure Environment**: Add your API key to `.env` file
3. **Install Dependencies**: `pip install -r requirements.txt`
4. **Run Application**: `streamlit run app.py`

### Option 2: Fallback Mode (No API Key Needed)
1. **Install Dependencies**: `pip install -r requirements.txt`
2. **Run Application**: `streamlit run app.py`
3. **Use Intelligent Algorithms**: Works perfectly without AI integration

## How to Use

1. **Fill Your Fitness Profile** (in the sidebar):
   - Enter your age, weight, and height
   - Select your fitness level (Beginner/Intermediate/Advanced)
   - Choose your fitness goals
   - Set workout duration and frequency preferences
   - Select available equipment
   - Note any physical limitations

2. **Generate AI Workout**:
   - Click "🤖 Generate AI Workout Plan"
   - Wait for Gemini AI to analyze your profile and create a custom plan

3. **Follow Your Workout**:
   - Review the warm-up exercises
   - Complete each main exercise with the specified sets/reps
   - Check off exercises as you complete them
   - Finish with the cool-down routine

4. **Track Progress**:
   - Save workouts to your history
   - View your BMI and fitness stats
   - Download workouts for offline use

## Workout Components

- **Warm-up**: Dynamic stretches and light cardio (5-10 minutes)
- **Main Workout**: Targeted exercises based on your goals and equipment
- **Cool-down**: Static stretches and recovery (5-10 minutes)

## Supported Equipment

- **No Equipment**: Bodyweight exercises only
- **Dumbbells**: Weight training exercises
- **Resistance Bands**: Band-based resistance training
- **Pull-up Bar**: Upper body pulling movements
- **Gym Access**: Full range of gym equipment

## Fitness Goals

- **Weight Loss**: High-intensity cardio and metabolic training
- **Muscle Building**: Strength training with progressive overload
- **Strength**: Low-rep, high-intensity compound movements
- **Endurance**: High-rep exercises with shorter rest periods
- **Flexibility**: Stretching and mobility work
- **General Fitness**: Balanced combination of all elements

## 🤖 AI vs Fallback Mode

### AI Mode (With Gemini API Key)
- **Dynamic Generation**: Each workout is uniquely created by AI
- **Contextual Awareness**: AI understands nuances in your profile
- **Personalized Instructions**: Custom form tips and safety advice
- **Adaptive Recommendations**: AI suggests modifications based on limitations
- **Motivational Content**: Personalized encouragement and tips

### Fallback Mode (No API Key Required)
- **Intelligent Algorithms**: Rule-based system with 20+ exercises
- **Smart Selection**: Exercises chosen based on goals and equipment
- **Proven Structure**: Time-tested workout programming principles
- **Instant Generation**: No API delays or dependencies
- **Full Functionality**: Complete workout experience

## 🛠️ Technical Stack

- **Frontend**: Streamlit web framework
- **AI Engine**: Google Gemini 1.5 Flash
- **Backend**: Python with intelligent algorithms
- **Exercise Database**: Comprehensive library of 20+ exercises
- **Fallback System**: Rule-based workout generation

## 📁 File Structure

```
workout-planner/
├── app.py                 # Main Streamlit application
├── workout_generator.py   # AI workout generation with Gemini
├── requirements.txt       # Python dependencies
├── .env                  # Gemini API key configuration
├── README.md             # This file
└── SETUP.md              # AI setup instructions
```

## Customization

The workout generator can be easily customized by:

1. **Adding New Exercises**: Extend the exercise database in `workout_generator.py`
2. **Modifying Logic**: Adjust the workout selection algorithms
3. **Styling**: Customize the Streamlit interface in `app.py`

## Future Enhancements

- Integration with OpenAI API for advanced AI recommendations
- User authentication and cloud storage
- Progress tracking with charts and analytics
- Video demonstrations for exercises
- Social features and workout sharing
- Mobile app version

## Contributing

Feel free to contribute by:
- Adding new exercises to the database
- Improving the workout generation algorithms
- Enhancing the user interface
- Adding new features

## License

This project is open source and available under the MIT License.
