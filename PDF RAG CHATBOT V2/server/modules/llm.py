# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain

# load_dotenv()

# def get_llm_chain():
#     llm = ChatGroq(
#         groq_api_key=os.getenv("GROQ_API_KEY"),
#         model_name="llama3-70b-8192"
#     )

#     prompt = PromptTemplate(
#         template="""
# You are a helpful assistant.
# Use the context below to answer the question.

# Context:
# {context}

# Question:
# {question}

# Answer clearly and accurately.
# """,
#         input_variables=["context", "question"]
#     )

#     return LLMChain(llm=llm, prompt=prompt)




# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain

# load_dotenv()

# def get_llm_chain():
#     llm = ChatGroq(
#         groq_api_key=os.getenv("GROQ_API_KEY"),
#         model_name="llama-3.1-8b-instant",
#         temperature=0.2
#     )

#     prompt = PromptTemplate(
#         template="""
# You are a helpful assistant.
# Answer the question using ONLY the provided context.
# If the answer is not present in the context, say you do not know.

# Context:
# {context}

# Question:
# {question}

# Answer:
# """,
#         input_variables=["context", "question"]
#     )

#     return LLMChain(llm=llm, prompt=prompt)






# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain

# load_dotenv()

# def get_llm_chain():
#     llm = ChatGroq(
#         groq_api_key=os.getenv("GROQ_API_KEY"),
#         model_name="qwen/qwen3-32b",
#         temperature=0.2
#     )

#     prompt = PromptTemplate(
#         template="""
# You are a helpful assistant.
# Answer the question using ONLY the provided context.
# If the answer is not present in the context, say "I don't know".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """,
#         input_variables=["context", "question"]
#     )

#     return LLMChain(llm=llm, prompt=prompt)




# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain

# load_dotenv()

# def get_llm_chain():
#     llm = ChatGroq(
#         groq_api_key=os.getenv("GROQ_API_KEY"),
#         model_name="openai/gpt-oss-20b",
#         temperature=0.2
#     )

#     prompt = PromptTemplate(
#         template="""
# You are a helpful assistant.
# Answer the question using ONLY the provided context.
# If the answer is not present in the context, say "I don't know".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """,
#         input_variables=["context", "question"]
#     )

#     return LLMChain(llm=llm, prompt=prompt)






# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain

# load_dotenv()

# def get_llm_chain():
#     llm = ChatGroq(
#         groq_api_key=os.getenv("GROQ_API_KEY"),
#         model_name="moonshotai/kimi-k2-instruct-0905",
#         temperature=0.2
#     )

#     prompt = PromptTemplate(
#         template="""
# You are a helpful assistant.
# Answer the question using ONLY the provided context.
# If the answer is not present in the context, say "I don't know".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """,
#         input_variables=["context", "question"]
#     )

#     return LLMChain(llm=llm, prompt=prompt)






# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain

# load_dotenv()

# def get_llm_chain():
#     llm = ChatGroq(
#         groq_api_key=os.getenv("GROQ_API_KEY"),
#         model_name="meta-llama/llama-4-maverick-17b-128e-instruct",
#         temperature=0.2
#     )

#     prompt = PromptTemplate(
#         template="""
# You are a helpful assistant.
# Answer the question using ONLY the provided context.
# If the answer is not present in the context, say "I don't know".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """,
#         input_variables=["context", "question"]
#     )

#     return LLMChain(llm=llm, prompt=prompt)






import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

load_dotenv()

def get_llm_chain():
    llm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="groq/compound-mini",
        temperature=0.2
    )

    prompt = PromptTemplate(
        template="""
You are a helpful assistant.
Answer the question using ONLY the provided context.
If the answer is not present in the context, say "I don't know".

Context:
{context}

Question:
{question}

Answer:
""",
        input_variables=["context", "question"]
    )

    return LLMChain(llm=llm, prompt=prompt)








# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain

# load_dotenv()

# def get_llm_chain():
#     llm = ChatGroq(
#         groq_api_key=os.getenv("GROQ_API_KEY"),
#         model_name="groq/compound",
#         temperature=0.2
#     )

#     prompt = PromptTemplate(
#         template="""
# You are a helpful assistant.
# Answer the question using ONLY the provided context.
# If the answer is not present in the context, say "I don't know".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """,
#         input_variables=["context", "question"]
#     )

#     return LLMChain(llm=llm, prompt=prompt)