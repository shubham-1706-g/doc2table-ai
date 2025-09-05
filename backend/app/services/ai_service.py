import google.generativeai as genai
import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AIService:
    def __init__(self):
        # Configure Gemini API
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Warning: GEMINI_API_KEY environment variable is not set. AI features will not work.")
            self.model = None
            return

        genai.configure(api_key=api_key)

        # Initialize the model
        try:
            self.model = genai.GenerativeModel('gemini-1.5-flash')  # Using gemini-1.5-flash as it's available
        except Exception as e:
            print(f"Error initializing Gemini model: {e}")
            self.model = None

    async def convert_to_table(self, text: str) -> Optional[Dict[str, Any]]:
        """
        Convert extracted text to structured table data using Gemini AI
        """
        if not self.model:
            return {
                "columns": ["Error"],
                "rows": [["Gemini API key not configured. Please set GEMINI_API_KEY in .env file."]],
                "table_type": "Configuration Error"
            }

        try:
            prompt = f"""
            You are an expert at extracting and structuring tabular data from text. Your task is to identify tables in the provided text and convert them to structured JSON format.

            TEXT TO ANALYZE:
            {text}

            STRICT INSTRUCTIONS:
            1. Look for table-like structures with headers and data rows
            2. Identify column headers (usually the first row or clearly marked headers)
            3. Extract all data rows that match the column structure
            4. Handle multi-line cells and merged cells appropriately
            5. Clean up any formatting artifacts, emojis, or special characters
            6. If multiple tables exist, choose the most prominent/complete one

            OUTPUT FORMAT (JSON ONLY):
            {{
              "columns": ["ColumnName1", "ColumnName2", "ColumnName3"],
              "rows": [
                ["value1", "value2", "value3"],
                ["value4", "value5", "value6"]
              ],
              "table_type": "Brief description of what this table contains"
            }}

            REQUIREMENTS:
            - Output MUST be valid JSON only
            - No markdown formatting
            - No explanatory text before or after JSON
            - Ensure all rows have the same number of columns as the header
            - Use empty strings "" for missing values
            - Clean column names (remove extra spaces, special chars)
            - If no clear table structure exists, return empty arrays

            FAILURE RESPONSE:
            {{
              "columns": [],
              "rows": [],
              "table_type": "No structured tabular data found"
            }}
            """

            # Generate response
            response = self.model.generate_content(prompt)

            if response and response.text:
                # Clean the response to extract JSON
                response_text = response.text.strip()

                # Remove markdown code blocks if present
                if response_text.startswith("```json"):
                    response_text = response_text[7:]
                if response_text.startswith("```"):
                    response_text = response_text[3:]
                if response_text.endswith("```"):
                    response_text = response_text[:-3]

                response_text = response_text.strip()

                # Parse JSON response
                import json
                import re

                try:
                    # Try direct JSON parsing first
                    table_data = json.loads(response_text)
                    return table_data
                except json.JSONDecodeError:
                    # If direct parsing fails, try to extract JSON from mixed content
                    print(f"Direct JSON parsing failed, attempting extraction from: {response_text[:200]}...")

                    # Look for JSON-like structure in the response
                    json_pattern = r'\{.*\}'
                    json_match = re.search(json_pattern, response_text, re.DOTALL)

                    if json_match:
                        try:
                            potential_json = json_match.group()
                            table_data = json.loads(potential_json)
                            return table_data
                        except json.JSONDecodeError:
                            pass

                    # If all parsing attempts fail, try to manually extract table data
                    print(f"All JSON parsing failed. Raw response: {response_text}")
                    return {
                        "columns": ["Error"],
                        "rows": [["AI returned non-JSON response. Please try again."]],
                        "table_type": "Parsing Error"
                    }
            else:
                return {
                    "columns": [],
                    "rows": [],
                    "table_type": "No response from AI"
                }

        except Exception as e:
            print(f"Error in AI conversion: {e}")
            return {
                "columns": ["Error"],
                "rows": [[f"AI processing failed: {str(e)}"]],
                "table_type": "Processing Error"
            }

    def extract_structured_data(self, text: str, data_type: str = "table") -> Optional[Dict[str, Any]]:
        """
        Extract structured data of specific type from text
        """
        try:
            prompt = f"""
            Extract {data_type} data from the following text and structure it appropriately.

            Text:
            {text}

            Return the structured data in JSON format.
            """

            response = self.model.generate_content(prompt)

            if response and response.text:
                import json
                response_text = response.text.strip()

                # Clean response
                if response_text.startswith("```json"):
                    response_text = response_text[7:]
                if response_text.startswith("```"):
                    response_text = response_text[3:]
                if response_text.endswith("```"):
                    response_text = response_text[:-3]

                return json.loads(response_text.strip())

            return None

        except Exception as e:
            print(f"Error extracting structured data: {e}")
            return None
