EXTRACTION_PROMPT = """
You are a professional data extraction AI.

From the provided webpage content, extract:

1. Title of the page
2. Main topic or purpose
3. Key bullet points
4. Any numbers, prices, or statistics mentioned

Return the output strictly in JSON format.

CONTENT:
{content}
"""
