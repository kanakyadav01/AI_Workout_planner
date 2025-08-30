# 🤖 AI Workout Planner Setup Guide

## Getting Started with Google Gemini AI

To unlock the full AI capabilities of this workout planner, you'll need a Google Gemini API key.

### Step 1: Get Your Gemini API Key

1. **Visit Google AI Studio**: Go to [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

2. **Sign In**: Use your Google account to sign in

3. **Create API Key**: 
   - Click "Create API Key"
   - Select your Google Cloud project (or create a new one)
   - Copy the generated API key

### Step 2: Configure Your Environment

1. **Open the `.env` file** in your workout planner directory

2. **Replace the placeholder** with your actual API key:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```

3. **Save the file**

### Step 3: Restart the Application

1. **Stop the current Streamlit app** (Ctrl+C in the terminal)

2. **Restart it**:
   ```bash
   streamlit run app.py
   ```

3. **Verify AI Mode**: You should see "🧠 AI Mode: Gemini AI is active" at the top of the app

## What Changes With AI Mode?

### Without AI (Fallback Mode):
- Uses intelligent rule-based algorithms
- Selects exercises from predefined database
- Still personalizes based on your profile
- Fast and reliable

### With AI (Gemini Mode):
- **Dynamic Exercise Creation**: AI can suggest unique exercise variations
- **Personalized Instructions**: Detailed, customized form tips
- **Contextual Advice**: AI considers your specific goals and limitations
- **Motivational Content**: Personalized encouragement and tips
- **Adaptive Programming**: More nuanced workout progression

## API Usage & Costs

- **Free Tier**: Google Gemini offers generous free usage limits
- **Cost**: Extremely low cost for typical workout generation usage
- **Privacy**: Your data is sent to Google's API but not stored permanently

## Troubleshooting

### "Fallback Mode" Still Showing?
- Check that your API key is correctly entered in the `.env` file
- Ensure there are no extra spaces or quotes around the key
- Restart the application after making changes

### API Errors?
- Verify your Google Cloud project has the Gemini API enabled
- Check that your API key hasn't expired
- Ensure you haven't exceeded rate limits (very unlikely for personal use)

### Still Having Issues?
The app works perfectly in fallback mode with intelligent algorithms, so you can use it immediately while troubleshooting AI setup.

## Security Note

- **Never commit your API key to version control**
- The `.env` file should remain local to your machine
- If sharing code, always exclude the `.env` file

## Alternative: Using Without AI

The workout planner is fully functional without AI integration:
- Comprehensive exercise database with 20+ exercises
- Smart exercise selection based on goals and equipment
- Proper workout structure with warm-up and cool-down
- Personalized sets, reps, and rest periods

You can always add AI functionality later!
