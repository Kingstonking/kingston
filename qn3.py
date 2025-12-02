from groq import Groq
i =input("enter the mode :")
cl=Groq(api_key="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")
st=cl.chat.completions.create(model="llama-3.3-70b-versatile",
                       
           messages =[{"role":"system","content":"ask the User to selects a mode: teacher, friend, strict mentor, programmer"},
                 {"role":"user","content":i}
                       ],

                 stream=True)
for chunk in st:
    print(chunk.choices[0].delta.content,end="")