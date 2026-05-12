import json


# we only use valid json from LLM
def safe_json_parse(response_text: str):
    try:
        return json.loads(response_text)
    except:
        return {
            "error": "Invalid JSON from LLM",
            "raw_output": response_text
        }