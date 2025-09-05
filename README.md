# AI Document to Table Converter

A modern web application that converts images and PDFs to structured tables using AI (Gemini 2.5 Flash API). Built with Python FastAPI backend and React frontend with Tailwind CSS.

## Features

- **File Upload**: Support for images (JPG, PNG, BMP, TIFF) and PDF files
- **OCR Processing**: Automatic text extraction using Tesseract OCR
- **AI-Powered Conversion**: Uses Google Gemini 2.5 Flash API to convert text to structured tables
- **Modern UI**: Clean, minimalist interface built with React and Tailwind CSS
- **Real-time Processing**: Live feedback during file processing
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## Project Structure

```
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── routes/         # API endpoints
│   │   ├── services/       # Business logic (OCR, AI)
│   │   └── __init__.py
│   ├── main.py             # FastAPI application
│   ├── requirements.txt    # Python dependencies
│   └── .env               # Environment variables
├── frontend/               # React SPA frontend
│   ├── src/
│   │   ├── App.jsx        # Main application component
│   │   └── index.css      # Tailwind CSS styles
│   ├── package.json       # Node dependencies
│   └── tailwind.config.js # Tailwind configuration
├── uploads/               # Temporary file storage
└── temp/                  # Processing temporary files
```

## Prerequisites

### Backend Requirements
- Python 3.8+
- Tesseract OCR installed on your system
- Poppler (for PDF processing)

### Frontend Requirements
- Node.js 16+
- npm or yarn

## Installation & Setup

### 1. Backend Setup

```powershell
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Set up environment variables
# Create a .env file in the backend directory with:
# GEMINI_API_KEY=your_actual_gemini_api_key_here
```

**Note**: You'll need to get a Gemini API key from Google AI Studio:
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Add it to your `.env` file as `GEMINI_API_KEY`

### 2. Frontend Setup

```powershell
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

### 3. System Dependencies

#### Windows - Tesseract OCR Installation
1. Download Tesseract from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install it (typically in `C:\Program Files\Tesseract-OCR\`)
3. Add to PATH or update the path in `ocr_service.py` if needed

#### Windows - Poppler Installation
Poppler is usually installed with `pdf2image`. If you encounter issues:
```powershell
pip install pdf2image
```

## Running the Application

### Start Backend
```powershell
cd backend
python main.py
```
The backend will run on `http://localhost:8000`

### Start Frontend
```powershell
cd frontend
npm run dev
```
The frontend will run on `http://localhost:3000`

### Access the Application
Open your browser and go to `http://localhost:3000`

## Usage

1. **Select File Type**: Choose between "Image" or "PDF"
2. **Upload File**: Click the upload area or drag and drop your file
3. **Convert**: Click "Convert to Table" to process the file
4. **View Results**: See the extracted text and generated table

## API Endpoints

### POST `/api/upload`
Upload and process a file to convert to table format.

**Request**: Multipart form data
- `file`: The image or PDF file
- `file_type`: Either "image" or "pdf"

**Response**:
```json
{
  "success": true,
  "filename": "document.pdf",
  "file_type": "pdf",
  "extracted_text": "Extracted text content...",
  "table_data": {
    "columns": ["Column1", "Column2"],
    "rows": [["value1", "value2"]],
    "table_type": "Data Table"
  }
}
```

### GET `/api/supported-formats`
Get supported file formats for each file type.

## Development

### Backend Development
- Uses FastAPI with automatic API documentation at `/docs`
- Hot reload enabled during development
- CORS configured for frontend development

### Frontend Development
- Uses Vite for fast development and building
- Tailwind CSS for styling
- Heroicons for icons
- Axios for API calls

## Troubleshooting

### Common Issues

1. **Tesseract not found**:
   - Ensure Tesseract is installed and in PATH
   - Or update the path in `ocr_service.py`

2. **Gemini API errors**:
   - Check your API key is correct and has credits
   - Verify the API key is in the `.env` file

3. **CORS errors**:
   - Backend is configured to accept requests from `http://localhost:3000`
   - If running on different ports, update CORS settings in `main.py`

4. **PDF processing issues**:
   - Ensure Poppler is installed
   - Check that PDF files aren't password protected

### File Size Limits
- Default upload size limit is configured in FastAPI
- Large files may take longer to process
- Consider file size limits for production deployment

## Production Deployment

### Backend
```powershell
# Install production dependencies
pip install -r requirements.txt

# Run with uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend
```powershell
# Build for production
npm run build

# Serve static files
npm run preview
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Technologies Used

- **Backend**: Python, FastAPI, Tesseract OCR, pdf2image, Google Gemini AI
- **Frontend**: React, Vite, Tailwind CSS, Heroicons, Axios
- **Development**: Windows PowerShell, npm, pip
