import pandas as pd

df = pd.read_csv('Cleaned_Air_Pollution.csv')

def classify_concern_level(score):
    """
    Converts the 0-10 concern score into a binary High/Low classification.
    Adjust the threshold (e.g., 5) as needed.
    """
    if score > 5:
        return 'High'
    else:
        return 'Low'

def generate_advice_by_concern(concern_score, user_data, privacy_mode=False):
    """
    Triggers advice based on the Concern Level (High/Low) instead of raw AQI.
    """
    concern_level = classify_concern_level(concern_score)
    
    advice = []
    advice.append(f"--- Report for Concern Score: {concern_score}/10 ({concern_level.upper()}) ---")

    if concern_level == 'High':
        advice.append("🚨 STATUS: HIGH CONCERN LEVEL")
        advice.append("General Actions:")
        advice.append("- The perceived pollution risk is high. Assume poor air quality.")
        advice.append("- Wear a mask (N95) if heading out.")
        
        if not privacy_mode:
            if user_data.get('Respiratory_difficulties') == 'Yes':
                advice.append("‼️ HEALTH: You have respiratory issues. High concern levels imply you should stay indoors.")
            
            if user_data.get('Parent') == 'Yes':
                advice.append("👨‍👩‍👧 FAMILY: Prevent children from playing outside until concern levels drop.")
                
            
            age = str(user_data.get('Age_group'))
            if '55' in age or '65' in age:
                advice.append("👴 SENIOR: High concern warrants strict indoor stay for older adults.")
        else:
            advice.append("(Specific health recommendations hidden - Privacy Mode ON)")

    else: # Low Concern
        advice.append("✅ STATUS: LOW CONCERN LEVEL")
        advice.append("- Perceived pollution risk is low.")
        advice.append("- Standard outdoor activities are likely safe.")
        
        if not privacy_mode and user_data.get('Respiratory_difficulties') == 'Yes':
            advice.append("NOTE: Even with low concern, keep your inhaler nearby just in case.")

    return "\n".join(advice)

sample_user = df.iloc[1] 

print("Testing with a user from the dataset:")
print(f"User Profile: Age {sample_user['Age_group']}, Score: {sample_user['High_air_pollution_concern']}")

print("\n" + generate_advice_by_concern(
    concern_score=sample_user['High_air_pollution_concern'], 
    user_data=sample_user, 
    privacy_mode=False
))

print("\n" + "="*40 + "\n")

print("Testing with a manual Low Score (3/10):")
manual_user = {'Age_group': '25 to 34', 'Parent': 'No', 'Respiratory_difficulties': 'No'}
print(generate_advice_by_concern(3, manual_user, privacy_mode=False))