from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROC_API_KEY")

# Initialize LLM for gemini
# llm = ChatGoogleGenerativeAI(
#     model="gemini-1.5-flash",
#     google_api_key=os.getenv("GEMINI_API_KEY"),
#     temperature=0.2  # lower = more deterministic
# )


# using groc to handle free api usage 
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key = os.getenv("GROC_API_KEY"),  # fast + free
    temperature=0
)

'''
# using manual parsing 
def extract_resume_data(text: str):
    prompt_template = PromptTemplate(
        input_variables=["resume_text"],
        template="""
You are an AI resume parser.

Extract the following:
- skills (list)
- experience (list)

Return ONLY valid JSON:

{{
  "skills": [],
  "experience": []
}}

Resume:
{resume_text}
"""
    )

    prompt = prompt_template.format(resume_text=text)

    response = llm.invoke(prompt)
'''

# using JSON parsing from langchain instead of manual t avoid pipeline breaking due to invalid JSON from LLM
# Defining expected output schema
from langchain_classic.output_parsers import StructuredOutputParser, ResponseSchema

schemas = [
    ResponseSchema(name="skills", description="List of skills"),
    ResponseSchema(name="experience", description="Work experience details"),
    ResponseSchema(name="Education", description="Work experience details"),
    ResponseSchema(name="Projects", description="details of projects")
]

parser = StructuredOutputParser.from_response_schemas(schemas)


def extract_resume_data(text: str):
    format_instructions = parser.get_format_instructions()

    prompt = PromptTemplate(
        input_variables=["resume_text", "format_instructions"],
        template="""
You are an expert resume parser.

Extract structured information from the resume.

IMPORTANT:
- Be accurate
- Do not hallucinate missing data
- If something is not present, return empty string or empty list

{format_instructions}

Resume:
{resume_text}
"""
    )

    final_prompt = prompt.format(
        resume_text=text,
        format_instructions=format_instructions
    )

    response = llm.invoke(final_prompt)
    parsed_output = parser.parse(response.content)

    return parsed_output