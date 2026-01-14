import ollama

response = ollama.chat(
    #model="tinyllama",
    model="llama3.1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant specialized in providing information about BellaVista Italian Restaurant."},
        {"role": "user", "content": "What's on the menu?"},
       # {"role": "assistant", "content": "BellaVista offers a variety of Italian dishes including pasta, pizza, and seafood."},
       # {"role": "user", "content": "Do you have vegan options?"}
    ]
)

print(response['message']['content'])