from langchain_aws import ChatBedrockConverse

def demo_chatbot(message):
    demo_llm = ChatBedrockConverse(
        credentials_profile_name="default",
        model="deepseek.v3.2",
        temperature=0.1,
        max_tokens=1000
    )
    return demo_llm.invoke(message)

response = demo_chatbot("What is an LLM?")
print(response)