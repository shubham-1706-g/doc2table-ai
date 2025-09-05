#!/usr/bin/env python3
import requests

def test_upload():
    """Test file upload to backend"""

    # Create a simple test image file (we'll use a text file for now)
    test_content = "Sample text for OCR testing\nName, Age, City\nJohn, 25, NYC"
    test_file_path = "test_sample.txt"

    with open(test_file_path, "w") as f:
        f.write(test_content)

    print("Testing file upload...")

    try:
        with open(test_file_path, "rb") as f:
            files = {"file": ("test_sample.txt", f, "text/plain")}
            data = {"file_type": "image"}

            response = requests.post(
                "http://localhost:8000/api/upload",
                files=files,
                data=data,
                timeout=60  # Longer timeout for processing
            )

        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print("✅ Upload successful!")
            print(f"Success: {result.get('success')}")
            print(f"Filename: {result.get('filename')}")
            print(f"Text extracted: {len(result.get('extracted_text', ''))} characters")

            if result.get('table_data'):
                print(f"Table columns: {result['table_data'].get('columns')}")
                print(f"Table rows: {len(result['table_data'].get('rows', []))}")
        else:
            print(f"❌ Upload failed: {response.text}")

    except Exception as e:
        print(f"❌ Error: {e}")

    finally:
        # Clean up
        import os
        try:
            os.remove(test_file_path)
        except:
            pass

if __name__ == "__main__":
    test_upload()
