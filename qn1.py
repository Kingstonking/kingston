with open("qn.txt","r")as f:
   co=f.read()

from groq import Groq
cl=Groq(api_key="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")
st=cl.chat.completions.create(model="llama-3.3-70b-versatile",
                              messages=[{"role":"system","content":" give a friendly answer"},
                                        {"role":"user","content":co}],
                                    stream=True    )
for chunk in st:
   print(chunk.choices[0].delta.content,end="")