from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
import os

load_dotenv()


llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0.2,
    api_key=os.getenv("MISTRAL_API_KEY")
)

print("\nAI-BUG-FIXER\n")
print("Enter the code snippet you want to fix (type 'exit' to quit):\n")
print("Note: For best results, provide a clear description of the issue along with the code snippet.\n")
print("When your code is completed just write END to indicate the end of your input.\n")

lines=[]

while True:
    input_line=input()
    if input_line.strip()=="END":
        break
    elif input_line.strip().lower()=="exit":
        print("Exiting the program. Goodbye!")
        exit()
    else:
        lines.append(input_line)

final_code="\n".join(lines)

prompt=f"""
You are well professional and a senior software developer who is very good at problem solving and identifying bugs.
When user pastes code observe it and analyse it carefully identify the bugs and give the result in the given format:

given code:
{final_code}

Error in your code:
.....

Required Fix:
.....

Explanation:
......

Final corrected code:
.....
"""

response=llm.invoke(prompt)
print(response.content)