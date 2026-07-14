import json
import re


def parse_json(response: str):

    # Remove Markdown JSON block
    response = re.sub(r"```json", "", response, flags=re.IGNORECASE)

    # Remove ending ```
    response = re.sub(r"```", "", response)

    # Remove extra spaces
    response = response.strip()

    return json.loads(response)