from groq import Groq
i=input("enter any topic:")
cl=Groq(api_key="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")
st=cl.chat.completions.create(model="llama-3.3-70b-versatile",
                
                messages=[{"role":"system","content":"reject harmful inputs,redirect user to safe topics and also explain why info cannot be provided"},
                         {"role":"user","content":""}],
    stream=True)
for chunk in st:
    print(chunk.choices[0].delta.content,end="")