import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# Set up argument parsing for the verbose flag
parser = argparse.ArgumentParser(description="A Gemini API chat script with a verbose option.")
parser.add_argument("initial_prompt", nargs="?", help="The initial prompt for the conversation.")
parser.add_argument("--verbose", "-v", action="store_true", help="Print token usage metadata.")
args = parser.parse_args()

# Initialize an empty list to hold the conversation history
messages = []

# Check for a command-line prompt and use it for the first turn
if args.initial_prompt:
    initial_prompt = args.initial_prompt
else:
    initial_prompt = input("Enter your initial prompt: ")

# Add the initial prompt to the messages list
messages.append(types.Content(role="user", parts=[types.Part(text=initial_prompt)]))    

# Start the conversational loop
while True:
    # Send the full conversation history to the API
    #response = client.models.generate_content(
    #    model="gemini-2.0-flash-001", 
    #    contents=messages,
    #)

    #for testing purposes
    # Create a fresh, empty list for the test conversation
    #test_messages = [types.Content(role="user", parts=[types.Part(text=initial_prompt)])]

    # Run the test with the system prompt
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )
    
    # Append the model's response to the history
    model_response = response.text
    messages.append(types.Content(role="model", parts=[types.Part(text=model_response)]))
    
    
    if args.verbose:
        print("User prompt:")
        print(messages[-2].parts[0].text)  # Print the last user prompt
    #print("\nResponse:")
    print(model_response)

    # If verbose flag is set, print token usage metadata
    if args.verbose:
        if response.usage_metadata:
            print("\nToken Counts:")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            print(f"Total Tokens: {response.usage_metadata.total_token_count}")
    #       Uncomment the following lines to see all available attributes in usage_metadata
            #print("\nAvailable attributes in usage_metadata:")
            #print(dir(response.usage_metadata))
        else:
            print("\n nToken usage metadata is not available.")
    
    # Prompt the user for the next input     
    #user_prompt = input("Enter your prompt: ")
    
    #if user_prompt.lower() in ["exit", "quit"]:
    #    print("Exiting the program.")
    #    break
        
    # Append the user's prompt to the messages list
    #messages.append(types.Content(role="user", parts=[types.Part(text=user_prompt)]))
    