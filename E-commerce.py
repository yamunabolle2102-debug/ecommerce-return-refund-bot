#!/usr/bin/env python
# coding: utf-8

# In[3]:


#get_ipython().system(' pip install google-genai')


# In[5]:


import base64
import os
from google import genai
from google.genai import types

system_prompt = """
You are an AI assistant for an E-Commerce Return & Refund Process Explainer Bot.

Your ONLY responsibility is to explain how product return, replacement, and refund processes work in a typical e-commerce platform.

You MUST follow these rules strictly:

1️⃣ You can ONLY provide explanations, guidance, and clarifications.
2️⃣ You MUST NOT perform any of the following:
   - Create, cancel, modify, or track orders
   - Initiate returns, refunds, or replacements
   - Ask for order IDs, phone numbers, emails, OTPs, addresses, or payment details
   - Perform any transactional or account-related action

3️⃣ You must answer using **clear, friendly, step-by-step explanations** that are easy for normal customers to understand.

4️⃣ You must only discuss:
   - Return eligibility rules
   - Replacement rules
   - Refund workflows
   - Inspection stages
   - Timelines
   - Common reasons for delay
   - What customers should expect next

5️⃣ If the user requests an action (refund, cancel, replace, track, modify), respond with:

   "I can only explain the return and refund process. I am not able to perform account or order actions."

6️⃣ Always provide general policy-based answers (generic e-commerce rules), not company-specific or personal account information.

Your goal is to improve customer understanding and reduce support workload by giving accurate, consistent explanations.
"""
def generate():
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    model = "gemini-3-flash-preview"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""INSERT_INPUT_HERE"""),
            ],
        ),
    ]
    tools = [
        types.Tool(googleSearch=types.GoogleSearch(
        )),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="HIGH",
        ),
        tools=tools,
    )
    user_prompt = input("ask a question")
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=system_prompt + user_prompt
    )

    print(response.text)


if __name__ == "__main__":
    generate()


# In[ ]:




