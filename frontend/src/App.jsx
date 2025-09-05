import { useState, useRef, useEffect } from 'react'
import axios from 'axios'
import { DocumentIcon, PhotoIcon, CloudArrowUpIcon, ArrowPathIcon, ClipboardIcon, CheckIcon } from '@heroicons/react/24/outline'
import { Button } from './components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from './components/ui/card'

function App() {
  const [fileType, setFileType] = useState('')
  const [selectedFile, setSelectedFile] = useState(null)
  const [isProcessing, setIsProcessing] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [showExtractedText, setShowExtractedText] = useState(false)
  const [copied, setCopied] = useState(false)
  const fileInputRef = useRef(null)

  // Copy table data to clipboard
  const copyTableToClipboard = async () => {
    if (!result?.table_data?.rows) return

    try {
      const headers = result.table_data.columns.join('\t')
      const rows = result.table_data.rows.map(row => row.join('\t')).join('\n')
      const tableText = `${headers}\n${rows}`

      await navigator.clipboard.writeText(tableText)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    } catch (err) {
      console.error('Failed to copy table:', err)
    }
  }

  // Fade in animations
  useEffect(() => {
    const elements = document.querySelectorAll('.fade-in-up')
    elements.forEach((el, index) => {
      el.style.animationDelay = `${index * 0.1}s`
    })
  }, [result])

  const handleFileSelect = (event) => {
    const file = event.target.files[0]
    if (file) {
      setSelectedFile(file)
      setError('')
      setResult(null)
    }
  }

  const handleUpload = async () => {
    if (!selectedFile || !fileType) {
      setError('Please select a file type and file')
      return
    }

    setIsProcessing(true)
    setError('')

    const formData = new FormData()
    formData.append('file', selectedFile)
    formData.append('file_type', fileType)

    try {
      const response = await axios.post('http://localhost:8000/api/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'An error occurred during processing')
    } finally {
      setIsProcessing(false)
    }
  }

  const resetForm = () => {
    setSelectedFile(null)
    setFileType('')
    setResult(null)
    setError('')
    if (fileInputRef.current) {
      fileInputRef.current.value = ''
    }
  }

  return (
    <div className="min-h-screen graph-paper-bg">
      <div className="max-w-6xl mx-auto px-6 py-8 pt-16">
        {/* Header */}
        <div className="text-center mb-12 fade-in-up">
          <h1 className="text-5xl font-bold text-gray-900 mb-6 font-times">
            AI Document to Table Converter
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto leading-relaxed font-inter">
            Upload images or PDFs and convert them to structured tables using AI
          </p>
        </div>

        {/* Main Card */}
        <Card className="max-w-5xl mx-auto fade-in-up">
          <CardContent className="p-8">
            {/* File Type Selection */}
            <div className="mb-8">
              <label className="block text-xl font-bold text-gray-900 mb-6">
                Select File Type
              </label>
              <div className="grid grid-cols-2 gap-8">
                <div
                  onClick={() => setFileType('image')}
                  className={`p-8 border-2 rounded-xl cursor-pointer transition-colors duration-200 ${
                    fileType === 'image'
                      ? 'border-[#E55A2B] bg-orange-50 text-orange-900 shadow-lg'
                      : 'border-gray-300 text-gray-700 bg-white hover:border-[#E55A2B] hover:bg-orange-50/20 hover:text-orange-900'
                  }`}
                >
                  <PhotoIcon className="w-16 h-16 mx-auto mb-4 text-[#E55A2B]" />
                  <span className="font-bold text-xl">Image</span>
                  <p className="text-sm text-gray-600 mt-4">JPG, PNG, BMP, TIFF</p>
                </div>
                <div
                  onClick={() => setFileType('pdf')}
                  className={`p-8 border-2 rounded-xl cursor-pointer transition-colors duration-200 ${
                    fileType === 'pdf'
                      ? 'border-[#E55A2B] bg-orange-50 text-orange-900 shadow-lg'
                      : 'border-gray-300 text-gray-700 bg-white hover:border-[#E55A2B] hover:bg-orange-50/20 hover:text-orange-900'
                  }`}
                >
                  <DocumentIcon className="w-16 h-16 mx-auto mb-4 text-[#E55A2B]" />
                  <span className="font-bold text-xl">PDF</span>
                  <p className="text-sm text-gray-600 mt-4">Portable Document Format</p>
                </div>
              </div>
            </div>

            {/* File Upload */}
            {fileType && (
              <div className="mb-8">
                <label className="block text-xl font-bold text-gray-900 mb-6">
                  Upload {fileType === 'image' ? 'Image' : 'PDF'} File
                </label>
                <div className="border-2 border-dashed border-gray-300 rounded-lg p-10 text-center bg-gray-50 hover:border-[#E55A2B] hover:bg-orange-50/20 transition-colors duration-200">
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept={fileType === 'image' ? 'image/*' : '.pdf'}
                    onChange={handleFileSelect}
                    className="hidden"
                    id="file-upload"
                  />
                  <label htmlFor="file-upload" className="cursor-pointer">
                    <CloudArrowUpIcon className="w-16 h-16 mx-auto text-[#E55A2B] mb-4" />
                    <p className="text-xl font-semibold text-gray-900 mb-4">
                      {selectedFile ? selectedFile.name : `Click to upload ${fileType}`}
                    </p>
                    <p className="text-sm text-gray-600">
                      {fileType === 'image'
                        ? 'Supported formats: JPG, PNG, BMP, TIFF'
                        : 'Supported format: PDF'
                      }
                    </p>
                  </label>
                </div>
              </div>
            )}

            {/* Action Buttons */}
            <div className="flex gap-6 mb-8">
              <Button
                onClick={handleUpload}
                disabled={!selectedFile || !fileType || isProcessing}
                className="flex-1 text-lg py-4"
              >
                {isProcessing ? (
                  <div className="flex items-center justify-center gap-3">
                    <ArrowPathIcon className="w-6 h-6 animate-spin" />
                    <span className="pulse">Processing...</span>
                  </div>
                ) : (
                  'Convert to Table'
                )}
              </Button>
              <Button
                onClick={resetForm}
                variant="secondary"
                className="px-8 py-4"
              >
                Reset
              </Button>
            </div>

            {/* Error Display */}
            {error && (
              <div className="mb-6 p-6 border-2 border-red-200 bg-red-50/80 rounded-lg shadow-sm">
                <p className="text-red-800 font-semibold">{error}</p>
              </div>
            )}

            {/* Results Section */}
            <div className="space-y-6">
              {/* Table Display - Main Result */}
              {result && result.table_data && result.table_data.columns && result.table_data.columns.length > 0 && (
                <div className="fade-in-up p-4 border-2 border-orange-200 rounded-lg bg-white">
                  <div className="overflow-x-auto">
                    <table className="min-w-full bg-white rounded-lg overflow-hidden border border-orange-300">
                        <thead>
                          <tr className="bg-orange-50 border-b border-orange-200">
                            {result.table_data.columns.map((column, index) => (
                              <th
                                key={index}
                                className="px-6 py-4 text-left text-sm font-semibold text-gray-900 border-r border-gray-200 last:border-r-0"
                              >
                                {column}
                              </th>
                            ))}
                          </tr>
                        </thead>
                        <tbody>
                          {result.table_data.rows.map((row, rowIndex) => (
                            <tr key={rowIndex} className="border-b border-gray-100 last:border-b-0">
                              {row.map((cell, cellIndex) => (
                                <td
                                  key={cellIndex}
                                  className="px-6 py-4 text-sm text-gray-900 border-r border-gray-100 last:border-r-0"
                                >
                                  {cell}
                                </td>
                              ))}
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>

                    {/* Copy Button */}
                    <div className="mt-6 flex justify-end">
                      <Button
                        onClick={copyTableToClipboard}
                        variant="outline"
                        className="flex items-center gap-2 hover:border-[#E55A2B] hover:bg-orange-50/20"
                      >
                        {copied ? (
                          <>
                            <CheckIcon className="w-4 h-4 text-green-600" />
                            Copied!
                          </>
                        ) : (
                          <>
                            <ClipboardIcon className="w-4 h-4" />
                            Copy Table
                          </>
                        )}
                      </Button>
                    </div>
                  </div>
              )}

              {/* No Table Found Message */}
              {result && (!result.table_data || !result.table_data.columns || result.table_data.columns.length === 0) && (
                <div className="fade-in-up p-8 border-2 border-orange-200 rounded-lg bg-white shadow-sm text-center">
                  <p className="text-gray-600 font-semibold text-lg">No tabular data found in the document</p>
                </div>
              )}

              {/* Extracted Text Toggle Button */}
              {result && result.extracted_text && (
                <div className="fade-in-up">
                  <Button
                    onClick={() => setShowExtractedText(!showExtractedText)}
                    variant="outline"
                    className="w-full hover:border-[#E55A2B] hover:bg-orange-50/20"
                  >
                    {showExtractedText ? 'Hide' : 'Show'} Extracted Text
                  </Button>
                </div>
              )}

              {/* Extracted Text - Collapsible */}
              {result && result.extracted_text && showExtractedText && (
                <div className="fade-in-up p-4 border-2 border-orange-200 rounded-lg bg-white">
                  <div className="bg-gray-50 p-6 rounded-lg max-h-64 overflow-y-auto border border-orange-300">
                    <pre className="text-sm text-gray-800 whitespace-pre-wrap font-mono leading-relaxed">
                      {result.extracted_text}
                    </pre>
                  </div>
                </div>
              )}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

export default App
