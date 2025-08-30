import google.generativeai as genai
import json
import os
from typing import Dict, List, Any
from dotenv import load_dotenv
import random

# Load environment variables
load_dotenv()

class WorkoutGenerator:
    def __init__(self):
        self.setup_gemini()
        self.fallback_exercises = self.load_fallback_exercises()
    
    def setup_gemini(self):
        """Initialize Gemini AI"""
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key and api_key != 'your_gemini_api_key_here':
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
            self.use_ai = True
        else:
            print("⚠️ Gemini API key not found. Using fallback mode.")
            self.use_ai = False
    
    def generate_workout(self, user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a personalized workout using Gemini AI or fallback"""
        if self.use_ai:
            try:
                return self.generate_ai_workout(user_profile)
            except Exception as e:
                print(f"AI generation failed: {e}")
                return self.generate_fallback_workout(user_profile)
        else:
            return self.generate_fallback_workout(user_profile)
    
    def generate_ai_workout(self, user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Generate workout using Gemini AI"""
        
        # Create detailed prompt for Gemini
        prompt = self.create_workout_prompt(user_profile)
        
        # Generate response from Gemini
        response = self.model.generate_content(prompt)
        
        # Parse the AI response
        workout_plan = self.parse_ai_response(response.text, user_profile)
        
        return workout_plan
    
    def create_workout_prompt(self, user_profile: Dict[str, Any]) -> str:
        """Create a detailed prompt for Gemini AI"""
        
        age = user_profile.get("age", 25)
        weight = user_profile.get("weight", 70)
        height = user_profile.get("height", 170)
        fitness_level = user_profile.get("fitness_level", "Intermediate")
        goals = ", ".join(user_profile.get("goals", ["General Fitness"]))
        duration = user_profile.get("workout_duration", "30-45 minutes")
        frequency = user_profile.get("workout_frequency", "3-4 times")
        equipment = ", ".join(user_profile.get("equipment", ["No Equipment"]))
        limitations = user_profile.get("limitations", "None")
        
        bmi = weight / ((height/100) ** 2)
        
        prompt = f"""
You are a certified personal trainer and fitness expert. Create a personalized workout plan based on the following user profile:

**User Profile:**
- Age: {age} years
- Weight: {weight} kg
- Height: {height} cm
- BMI: {bmi:.1f}
- Fitness Level: {fitness_level}
- Goals: {goals}
- Preferred Duration: {duration}
- Workout Frequency: {frequency}
- Available Equipment: {equipment}
- Physical Limitations: {limitations}

**Instructions:**
1. Create a complete workout plan with warm-up, main exercises, and cool-down
2. Select 6-8 main exercises that match the user's goals and equipment
3. Provide specific sets, reps, and rest periods based on fitness level
4. Include detailed instructions and form tips for each exercise
5. Consider the user's limitations and modify exercises accordingly
6. Make it challenging but appropriate for their fitness level

**Response Format (JSON):**
{{
    "estimated_duration": "duration in minutes",
    "difficulty": "difficulty level",
    "target_goals": ["list of goals"],
    "equipment_used": ["list of equipment"],
    "warm_up": [
        {{
            "name": "exercise name",
            "description": "brief description with duration"
        }}
    ],
    "exercises": [
        {{
            "name": "exercise name",
            "target_muscles": "primary muscles worked",
            "instructions": "detailed step-by-step instructions",
            "tips": "form tips and safety advice",
            "sets": number,
            "reps": "rep range or time",
            "rest": "rest period"
        }}
    ],
    "cool_down": [
        {{
            "name": "stretch name",
            "description": "description with duration"
        }}
    ],
    "ai_notes": "Additional personalized advice and motivation"
}}

Please ensure the workout is safe, effective, and tailored specifically to this user's profile. Focus on proper form and progressive difficulty.
"""
        
        return prompt
    
    def parse_ai_response(self, response_text: str, user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Parse and validate AI response"""
        try:
            # Try to extract JSON from the response
            import re
            
            # Find JSON content in the response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                workout_data = json.loads(json_str)
                
                # Validate and enhance the workout data
                workout_data = self.validate_workout_data(workout_data, user_profile)
                
                return workout_data
            else:
                # If no JSON found, try to parse the text response
                return self.parse_text_response(response_text, user_profile)
                
        except Exception as e:
            print(f"Error parsing AI response: {e}")
            return self.generate_fallback_workout(user_profile)
    
    def parse_text_response(self, response_text: str, user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Parse text-based AI response when JSON parsing fails"""
        lines = response_text.split('\n')
        
        # Extract workout info from text
        exercises = []
        current_exercise = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Look for exercise patterns
            if any(keyword in line.lower() for keyword in ['exercise', 'workout', 'sets', 'reps']):
                if 'exercise' in line.lower() and ':' in line:
                    if current_exercise:
                        exercises.append(current_exercise)
                    current_exercise = {
                        'name': line.split(':')[1].strip(),
                        'target_muscles': 'Various',
                        'instructions': 'Perform with proper form',
                        'tips': 'Focus on controlled movement',
                        'sets': 3,
                        'reps': '10-12',
                        'rest': '60 seconds'
                    }
        
        if current_exercise:
            exercises.append(current_exercise)
        
        # If no exercises extracted, use fallback
        if not exercises:
            return self.generate_fallback_workout(user_profile)
        
        # Create workout structure
        workout_plan = {
            "estimated_duration": user_profile.get("workout_duration", "30-45 minutes"),
            "difficulty": user_profile.get("fitness_level", "Intermediate"),
            "target_goals": user_profile.get("goals", ["General Fitness"]),
            "equipment_used": user_profile.get("equipment", ["No Equipment"]),
            "warm_up": self.get_standard_warmup(),
            "exercises": exercises[:8],  # Limit to 8 exercises
            "cool_down": self.get_standard_cooldown(),
            "ai_notes": "Workout generated with AI assistance. Focus on proper form and listen to your body."
        }
        
        return workout_plan
    
    def validate_workout_data(self, workout_data: Dict[str, Any], user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Validate and enhance AI-generated workout data"""
        
        # Ensure required fields exist
        if 'exercises' not in workout_data:
            workout_data['exercises'] = []
        
        if 'warm_up' not in workout_data:
            workout_data['warm_up'] = self.get_standard_warmup()
        
        if 'cool_down' not in workout_data:
            workout_data['cool_down'] = self.get_standard_cooldown()
        
        # Validate exercises
        validated_exercises = []
        for exercise in workout_data.get('exercises', []):
            validated_exercise = {
                'name': exercise.get('name', 'Unknown Exercise'),
                'target_muscles': exercise.get('target_muscles', 'Various'),
                'instructions': exercise.get('instructions', 'Perform with proper form'),
                'tips': exercise.get('tips', 'Focus on controlled movement'),
                'sets': self.validate_sets(exercise.get('sets', 3)),
                'reps': exercise.get('reps', '10-12'),
                'rest': exercise.get('rest', '60 seconds')
            }
            validated_exercises.append(validated_exercise)
        
        workout_data['exercises'] = validated_exercises
        
        # Set defaults for missing fields
        workout_data.setdefault('estimated_duration', user_profile.get('workout_duration', '30-45 minutes'))
        workout_data.setdefault('difficulty', user_profile.get('fitness_level', 'Intermediate'))
        workout_data.setdefault('target_goals', user_profile.get('goals', ['General Fitness']))
        workout_data.setdefault('equipment_used', user_profile.get('equipment', ['No Equipment']))
        
        return workout_data
    
    def validate_sets(self, sets_value) -> int:
        """Validate and convert sets value to integer"""
        try:
            if isinstance(sets_value, (int, float)):
                return max(1, min(6, int(sets_value)))  # Limit between 1-6 sets
            elif isinstance(sets_value, str):
                import re
                numbers = re.findall(r'\d+', sets_value)
                if numbers:
                    return max(1, min(6, int(numbers[0])))
            return 3  # Default
        except:
            return 3
    
    def generate_fallback_workout(self, user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Generate workout using rule-based system when AI is not available"""
        
        fitness_level = user_profile.get("fitness_level", "Intermediate").lower()
        goals = user_profile.get("goals", ["General Fitness"])
        equipment = user_profile.get("equipment", ["No Equipment"])
        
        # Select exercises based on goals and equipment
        selected_exercises = self.select_fallback_exercises(goals, equipment, fitness_level)
        
        # Create workout plan
        workout_plan = {
            "estimated_duration": user_profile.get("workout_duration", "30-45 minutes"),
            "difficulty": user_profile.get("fitness_level", "Intermediate"),
            "target_goals": goals,
            "equipment_used": equipment,
            "warm_up": self.get_standard_warmup(),
            "exercises": selected_exercises,
            "cool_down": self.get_standard_cooldown(),
            "ai_notes": "Workout generated using intelligent algorithms. Adjust intensity as needed."
        }
        
        return workout_plan
    
    def select_fallback_exercises(self, goals: List[str], equipment: List[str], fitness_level: str) -> List[Dict]:
        """Select exercises for fallback mode"""
        
        # Determine exercise focus based on goals
        if any(goal in ["Weight Loss", "Endurance"] for goal in goals):
            exercise_types = ["cardio", "compound", "core"]
        elif any(goal in ["Muscle Building", "Strength"] for goal in goals):
            exercise_types = ["strength", "compound", "isolation"]
        else:
            exercise_types = ["compound", "cardio", "core", "strength"]
        
        # Select exercises
        selected = []
        
        # Get exercises for each type
        for ex_type in exercise_types:
            if ex_type in self.fallback_exercises:
                available = [ex for ex in self.fallback_exercises[ex_type] 
                           if self.is_equipment_compatible(ex, equipment)]
                
                if available:
                    # Select 2 exercises per type
                    selected.extend(random.sample(available, min(2, len(available))))
        
        # Adjust parameters based on fitness level
        for exercise in selected:
            if fitness_level == "beginner":
                exercise["sets"] = max(2, exercise.get("sets", 3) - 1)
                exercise["rest"] = "60-90 seconds"
            elif fitness_level == "advanced":
                exercise["sets"] = exercise.get("sets", 3) + 1
                exercise["rest"] = "45-60 seconds"
            else:
                exercise["rest"] = "45-75 seconds"
        
        return selected[:8]  # Limit to 8 exercises
    
    def is_equipment_compatible(self, exercise: Dict, available_equipment: List[str]) -> bool:
        """Check if exercise is compatible with available equipment"""
        required_equipment = exercise.get("required_equipment", "bodyweight").lower()
        
        if required_equipment == "bodyweight" or "No Equipment" in available_equipment:
            return True
        
        equipment_mapping = {
            "dumbbell": "Dumbbells",
            "resistance_band": "Resistance Bands",
            "pullup_bar": "Pull-up Bar"
        }
        
        return any(equipment_mapping.get(required_equipment, required_equipment) in available_equipment)
    
    def get_standard_warmup(self) -> List[Dict]:
        """Return standard warm-up exercises"""
        return [
            {"name": "Arm Circles", "description": "10 forward, 10 backward - loosens shoulders"},
            {"name": "Leg Swings", "description": "10 each direction per leg - warms hip joints"},
            {"name": "Jumping Jacks", "description": "30 seconds - elevates heart rate"},
            {"name": "High Knees", "description": "30 seconds - activates hip flexors"},
            {"name": "Butt Kicks", "description": "30 seconds - warms hamstrings"}
        ]
    
    def get_standard_cooldown(self) -> List[Dict]:
        """Return standard cool-down stretches"""
        return [
            {"name": "Forward Fold", "description": "Hold for 30 seconds - stretches hamstrings"},
            {"name": "Quad Stretch", "description": "30 seconds each leg - releases quadriceps"},
            {"name": "Shoulder Stretch", "description": "30 seconds each arm - opens shoulders"},
            {"name": "Chest Stretch", "description": "Hold for 30 seconds - counteracts pushing movements"},
            {"name": "Deep Breathing", "description": "5 deep breaths - promotes recovery"}
        ]
    
    def load_fallback_exercises(self) -> Dict[str, List[Dict]]:
        """Load exercise database for fallback mode"""
        return {
            "compound": [
                {
                    "name": "Push-ups",
                    "target_muscles": "Chest, Shoulders, Triceps, Core",
                    "instructions": "Start in plank position, lower body until chest nearly touches floor, push back up maintaining straight line",
                    "tips": "Keep core engaged, don't let hips sag. Modify on knees if needed",
                    "sets": 3,
                    "reps": "8-15",
                    "required_equipment": "bodyweight"
                },
                {
                    "name": "Bodyweight Squats",
                    "target_muscles": "Quadriceps, Glutes, Hamstrings, Core",
                    "instructions": "Feet shoulder-width apart, lower hips back and down, keep chest up, return to standing",
                    "tips": "Weight in heels, knees track over toes, go as low as mobility allows",
                    "sets": 3,
                    "reps": "12-20",
                    "required_equipment": "bodyweight"
                },
                {
                    "name": "Burpees",
                    "target_muscles": "Full Body, Cardiovascular",
                    "instructions": "Squat down, place hands on floor, jump feet back to plank, do push-up, jump feet to hands, explosive jump up",
                    "tips": "Land softly, maintain form even when tired, modify by stepping back instead of jumping",
                    "sets": 3,
                    "reps": "5-12",
                    "required_equipment": "bodyweight"
                }
            ],
            "cardio": [
                {
                    "name": "Mountain Climbers",
                    "target_muscles": "Core, Shoulders, Cardiovascular",
                    "instructions": "In plank position, alternate bringing knees to chest rapidly while maintaining plank",
                    "tips": "Keep hips level, core tight, controlled movement over speed",
                    "sets": 3,
                    "reps": "20-30 each leg",
                    "required_equipment": "bodyweight"
                },
                {
                    "name": "Jump Squats",
                    "target_muscles": "Quadriceps, Glutes, Calves, Cardiovascular",
                    "instructions": "Perform squat, then explode up into jump, land softly and immediately go into next squat",
                    "tips": "Land on balls of feet, absorb impact with muscles, maintain squat depth",
                    "sets": 3,
                    "reps": "10-15",
                    "required_equipment": "bodyweight"
                }
            ],
            "core": [
                {
                    "name": "Plank",
                    "target_muscles": "Core, Shoulders, Glutes",
                    "instructions": "Hold forearm plank position, straight line from head to heels, engage entire core",
                    "tips": "Don't let hips sag or pike up, breathe normally, build up hold time gradually",
                    "sets": 3,
                    "reps": "30-60 seconds",
                    "required_equipment": "bodyweight"
                },
                {
                    "name": "Bicycle Crunches",
                    "target_muscles": "Abs, Obliques",
                    "instructions": "Lie on back, hands behind head, alternate bringing opposite elbow to knee while extending other leg",
                    "tips": "Rotate from core not neck, slow controlled movement, don't pull on head",
                    "sets": 3,
                    "reps": "15-20 each side",
                    "required_equipment": "bodyweight"
                }
            ],
            "strength": [
                {
                    "name": "Pike Push-ups",
                    "target_muscles": "Shoulders, Triceps, Upper Chest",
                    "instructions": "Start in downward dog position, lower head toward hands, push back up",
                    "tips": "Keep legs straight, focus on shoulder strength, progress toward handstand push-up",
                    "sets": 3,
                    "reps": "6-12",
                    "required_equipment": "bodyweight"
                },
                {
                    "name": "Single Leg Squats (Pistol Progression)",
                    "target_muscles": "Quadriceps, Glutes, Core, Balance",
                    "instructions": "Stand on one leg, extend other leg forward, squat down on standing leg, return to start",
                    "tips": "Use chair for support initially, focus on control, build strength gradually",
                    "sets": 3,
                    "reps": "5-10 each leg",
                    "required_equipment": "bodyweight"
                }
            ],
            "isolation": [
                {
                    "name": "Tricep Dips",
                    "target_muscles": "Triceps, Shoulders",
                    "instructions": "Using chair or bench, lower body by bending elbows, push back up",
                    "tips": "Keep elbows close to body, don't go too low, feet closer = easier",
                    "sets": 3,
                    "reps": "8-15",
                    "required_equipment": "bodyweight"
                },
                {
                    "name": "Glute Bridges",
                    "target_muscles": "Glutes, Hamstrings, Core",
                    "instructions": "Lie on back, knees bent, lift hips up by squeezing glutes, lower with control",
                    "tips": "Pause at top, don't arch back excessively, feel it in glutes not back",
                    "sets": 3,
                    "reps": "15-25",
                    "required_equipment": "bodyweight"
                }
            ]
        }
