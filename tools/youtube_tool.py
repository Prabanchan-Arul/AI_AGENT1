from youtube_transcript_api import YouTubeTranscriptApi
from langchain.tools import tool
import re

@tool
def get_youtube_transcript(url_or_id: str) -> str:
    """Get the transcript of a YouTube video. Useful for extracting information from educational videos."""
    try:
        # Extract video ID
        video_id_match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11}).*", url_or_id)
        video_id = video_id_match.group(1) if video_id_match else url_or_id
        
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        text = " ".join([t['text'] for t in transcript_list])
        return text[:8000] # Cap text
    except Exception as e:
        return f"Error fetching YouTube transcript: {e}"
