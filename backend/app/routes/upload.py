from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from fastapi.responses import JSONResponse
from typing import Optional
import os
import uuid
from pathlib import Path

from ..services.ocr_service import OCRService
from ..services.ai_service import AIService

router = APIRouter()
ocr_service = OCRService()
ai_service = AIService()

@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    file_type: str = Form(..., description="Type of file: 'image' or 'pdf'")
):
    """
    Upload and process an image or PDF file to extract tables using AI
    """
    try:
        # Validate file type
        if file_type not in ["image", "pdf"]:
            raise HTTPException(status_code=400, detail="Invalid file type. Must be 'image' or 'pdf'")

        # Validate file extension
        allowed_extensions = {
            "image": [".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif"],
            "pdf": [".pdf"]
        }

        file_extension = Path(file.filename).suffix.lower()
        if file_extension not in allowed_extensions[file_type]:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file extension for {file_type}. Allowed: {allowed_extensions[file_type]}"
            )

        # Generate unique filename
        unique_id = str(uuid.uuid4())
        filename = f"{unique_id}_{file.filename}"
        file_path = Path("uploads") / filename

        # Save uploaded file
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)

        # Extract text using OCR
        if file_type == "pdf":
            extracted_text = ocr_service.process_pdf(str(file_path))
        else:
            extracted_text = ocr_service.process_image(str(file_path))

        if not extracted_text:
            raise HTTPException(status_code=400, detail="Could not extract text from the file")

        # Convert to table using AI
        table_data = await ai_service.convert_to_table(extracted_text)

        # Clean up uploaded file
        os.remove(file_path)

        return JSONResponse(
            content={
                "success": True,
                "filename": file.filename,
                "file_type": file_type,
                "extracted_text": extracted_text,
                "table_data": table_data
            },
            status_code=200
        )

    except HTTPException:
        raise
    except Exception as e:
        # Clean up file if it exists
        if 'file_path' in locals() and file_path.exists():
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

@router.get("/supported-formats")
async def get_supported_formats():
    """Get supported file formats"""
    return {
        "image": [".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif"],
        "pdf": [".pdf"]
    }
