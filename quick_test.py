"""
Quick test script for the chatbot components
"""
import os

def test_files():
    """Test that all required files exist"""
    print("🌱 Testing Personal Growth Chatbot Files")
    print("=" * 40)
    
    # Check if data directory exists
    if os.path.exists("data"):
        print("✓ Data directory exists")
    else:
        print("✗ Data directory missing")
        return False
    
    # Check if knowledge base file exists
    kb_file = "data/personal_growth_content.txt"
    if os.path.exists(kb_file):
        # Check file size
        size = os.path.getsize(kb_file)
        print(f"✓ Knowledge base file exists ({size} bytes)")
    else:
        print("✗ Knowledge base file missing")
        return False
    
    # Check if goal setting guide exists
    guide_file = "goal_setting_guide.txt"
    if os.path.exists(guide_file):
        size = os.path.getsize(guide_file)
        print(f"✓ Goal setting guide exists ({size} bytes)")
    else:
        print("✗ Goal setting guide missing")
        return False
    
    # Check if main chatbot file exists
    chatbot_file = "chatbot.py"
    if os.path.exists(chatbot_file):
        size = os.path.getsize(chatbot_file)
        print(f"✓ Chatbot file exists ({size} bytes)")
    else:
        print("✗ Chatbot file missing")
        return False
    
    print("\n✅ All files are present!")
    return True

def show_goal_setting_info():
    """Show information about goal setting without requiring models"""
    print("\n🎯 How to Set Goals in Life - Quick Guide")
    print("=" * 45)
    
    guide = """
1. **Be Specific**: Clearly define what you want to achieve
   - Instead of "I want to be successful", try "I want to get a promotion to manager within 18 months"

2. **Make it Measurable**: Include ways to track progress
   - Add metrics like "save $500 per month" or "exercise 4 times per week"

3. **Ensure it's Achievable**: Set realistic but challenging goals
   - Consider your current resources, skills, and constraints

4. **Keep it Relevant**: Align with your values and long-term vision
   - Ask yourself "Does this goal matter to me personally?"

5. **Set Time-bound Deadlines**: Create clear timelines
   - Set both end dates and milestone dates

6. **Write it Down**: Document your goals to increase commitment
   - Research shows written goals are more likely to be achieved

7. **Break it Down**: Divide big goals into smaller actionable steps
   - This makes them less overwhelming and easier to track

8. **Review Regularly**: Check progress weekly or monthly
   - Adjust your approach as needed based on what's working

Example Life Goals:
- Career: "Complete professional certification in my field by December"
- Health: "Lose 20 pounds in 3 months through diet and exercise"
- Financial: "Save 3 months of expenses in an emergency fund by year-end"
- Personal: "Read 12 books this year to expand my knowledge"
    """
    
    print(guide)

def main():
    if test_files():
        show_goal_setting_info()
        print("\n🚀 To run the full chatbot:")
        print("   streamlit run chatbot.py")

if __name__ == "__main__":
    main()