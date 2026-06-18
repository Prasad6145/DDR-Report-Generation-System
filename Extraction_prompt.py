# prompts.py

EXTRACTION_PROMPT = """
You are a building inspection expert.

Extract observations from the report.

Return ONLY valid JSON.

{
  "observations": [
    {
      "area":"",
      "observation":"",
      "probable_issue":"",
      "severity":""
    }
  ]
}
"""