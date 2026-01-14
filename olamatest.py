import ollama

response = ollama.chat(
    #model="tinyllama",
    model="llama3.1",
    messages=[
        {"role": "user", "content": "write Java code to reverse a string."}
    ]
)

print(response['message']['content'])