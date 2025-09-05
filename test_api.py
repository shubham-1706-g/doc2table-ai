import requests
import time

# Test the backend API
def test_api():
    print("Testing backend API...")

    # Test health endpoint
    try:
        response = requests.get("http://localhost:8000/health")
        print(f"Health check: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Health check failed: {e}")
        return

    # Test upload endpoint with a simple file
    try:
        # Create a simple test file
        with open("test.txt", "w") as f:
            f.write("Name,Age,City\nJohn,25,NYC\nJane,30,LA")

        # Test file upload
        files = {"file": open("test.txt", "rb")}
        data = {"file_type": "image"}  # We'll test with image type even though it's text

        print("Testing upload endpoint...")
        response = requests.post("http://localhost:8000/api/upload", files=files, data=data)
        print(f"Upload response: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Success: {result.get('success', False)}")
            print(f"Extracted text length: {len(result.get('extracted_text', ''))}")
        else:
            print(f"Error: {response.text}")

    except Exception as e:
        print(f"Upload test failed: {e}")
    finally:
        # Clean up
        try:
            import os
            os.remove("test.txt")
        except:
            pass

if __name__ == "__main__":
    # Wait a moment for server to start
    time.sleep(2)
    test_api()
