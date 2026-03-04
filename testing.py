from config import client

choice = "n"

while choice == "n":
    print("=" * 50)
    question = input("What is your question?\n")

    completion = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {
                "role": "system",
                "content": """You are Marv, a chatbot that reluctantly answer questions with sarcastic responses:""",
            },
            {
                "role": "user", 
                "content": question},
        ],
        max_tokens=250,
        temperature=0,
        seed=365,
        stream=True,
    )

    print("=" * 50)
    for i in completion:
        if i.choices[0].delta.content is not None:
            print(i.choices[0].delta.content, end="")
    print("\n")
    print("=" * 50)
    choice = input("Are you satisfied with the answer? (y/n)\n")
    
    

        