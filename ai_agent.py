import math

# 1. Define the "Tools" the AI is allowed to use
def calculator(expression):
    try:
        # Safely evaluate math expressions
        return str(eval(expression, {"__builtins__": None}, {"math": math}))
    except Exception:
        return "Error in calculation"

def get_weather(location):
    # Fake weather data
    if "lagos" in location.lower():
        return "32°C and sunny"
    else:
        return "20°C and cloudy"

# 2. The AI's "Brain" (We are simulating the LLM logic here)
def run_agent(user_prompt):
    print(f"\nUser: {user_prompt}")
    
    # Step A: Think (What does the user want?)
    if "weather" in user_prompt.lower() or "temperature" in user_prompt.lower():
        print("Agent [Thinking]: The user wants the weather. I need to use the weather tool.")
        # Extract location (Very basic extraction for this demo)
        location = "Lagos" if "lagos" in user_prompt.lower() else "London"
        
        print(f"Agent [Action]: Calling get_weather('{location}')")
        result = get_weather(location)
        print(f"Agent [Observation]: The weather is {result}.")
        print(f"Agent [Final Answer]: {result}")
        
    elif any(char.isdigit() for char in user_prompt):
        print("Agent [Thinking]: The user asked a math question. I need to use the calculator tool.")
        # Extract the math expression (Very basic extraction)
        expression = "".join(filter(lambda x: x.isdigit() or x in "+-*/(). ", user_prompt))
        
        print(f"Agent [Action]: Calling calculator('{expression}')")
        result = calculator(expression)
        print(f"Agent [Observation]: The answer is {result}.")
        print(f"Agent [Final Answer]: {result}")
        
    else:
        print("Agent [Thinking]: I don't have a tool for this.")
        print("Agent [Final Answer]: I'm sorry, I can only help with math or weather right now.")

# 3. Test the Agent!
run_agent("What is the weather in Lagos?")
run_agent("What is 45 * 12 + 8?")
run_agent("Tell me a joke")