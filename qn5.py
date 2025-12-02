from groq import Groq
i=input("enter:")
cl=Groq(api_key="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")
st=cl.chat.completions.create(model="llama-3.3-70b-versatile",
                
                messages=[{"role":"system","content":"explain the answer for the prompt like Thought , action and result also give the topic as thoughts, action and result by using it solve a problems"},
                         {"role":"user","content":""}],
    stream=True)
for chunk in st:
    print(chunk.choices[0].delta.content,end="")