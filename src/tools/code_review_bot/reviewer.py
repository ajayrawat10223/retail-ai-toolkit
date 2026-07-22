import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from models.gpt_client import GPTClient

client = GPTClient()

code = """
def add(a,b):
 return a+b
"""

prompt = f"""
You are a Senior Python Code Reviewer.

Review the following code.

Return:

1. Issues
2. Improvements
3. Best Practices
4. Improved Code

Code:

{code}
"""

response = client.generate(prompt)

print(response)