from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_groq import ChatGroq
import re

load_dotenv()

model = ChatGroq(
    model="llama-3.1-8b-instant"
)


def get_answer(url, question):

    video_id = re.search(r"v=([^&]+)", url).group(1)

    ytt_api = YouTubeTranscriptApi()

    transcript = ytt_api.fetch(video_id)

    transcript_text = " ".join(
        [item.text for item in transcript]
    )

    prompt = f"""
    You are a helpful YouTube assistant.

    Transcript:
    {transcript_text}

    Question:
    {question}

    Answer the question based only on the transcript.
    """

    response = model.invoke(prompt)

    return response.content