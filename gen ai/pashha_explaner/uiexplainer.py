from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
import streamlit as st

load_dotenv()

model = ChatGroq(model="llama-3.1-8b-instant", temperature=0.9)

class Movie(BaseModel):
    title: str = Field(..., description="The title of the movie")
    release_year: int = Field(..., description="The year the movie was released")
    genre: str = Field(..., description="The genre of the movie")
    main_characters: List[str] = Field(..., description="A list of the main characters in the movie")
    plot_summary: str = Field(..., description="A brief summary of the movie's plot")
    ratting: Optional[float] = Field(None, description="The movie's rating (if available)")

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    ("system", "extract movie information from the paragraph {format_instructions}"),
    ("human", "{paragraph}")
])

# ---------------- STREAMLIT UI ----------------

st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬"
)

st.title("🎬 Movie Information Extractor")

para = st.text_area(
    "Paste Movie Description",
    height=250
)

if st.button("Extract Information"):

    if para:

        with st.spinner("Extracting movie details..."):

            final_prompt = prompt.invoke({
                "paragraph": para,
                "format_instructions": parser.get_format_instructions()
            })

            response = model.invoke(final_prompt)

            st.subheader("Extracted Information")
            st.code(response.content, language="json")

    else:
        st.warning("Please enter a movie description.")