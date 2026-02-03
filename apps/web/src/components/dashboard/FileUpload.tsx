"use client"

import { useState } from "react"
import { Upload, FileText, CheckCircle, AlertCircle, Loader2 } from "lucide-react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"

export function FileUpload() {
  const [file, setFile] = useState<File | null>(null)
  const [uploading, setUploading] = useState(false)
  const [status, setStatus] = useState<"idle" | "success" | "error">("idle")
  const [message, setMessage] = useState("")

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0])
      setStatus("idle")
      setMessage("")
    }
  }

  const handleUpload = async () => {
    if (!file) return

    setUploading(true)
    setStatus("idle")

    const formData = new FormData()
    formData.append("file", file)

    try {
      const response = await fetch("http://localhost:4000/api/integrations/upload", {
        method: "POST",
        body: formData,
      })

      if (!response.ok) throw new Error("Upload failed")

      const result = await response.json()
      setStatus("success")
      setMessage(`Successfully processed ${result.vector_store?.chunks_added || 0} chunks from ${file.name}`)
      setFile(null)
    } catch (error) {
      console.error(error)
      setStatus("error")
      setMessage("Failed to upload document. Please try again.")
    } finally {
      setUploading(false)
    }
  }

  return (
    <Card className="w-full shadow-sm hover:shadow-md transition-shadow">
      <CardHeader>
        <CardTitle className="text-lg flex items-center gap-2">
          <Upload className="w-5 h-5" />
          Upload Data Source
        </CardTitle>
        <CardDescription>
          Upload PDF, TXT or DOCX to analyze
        </CardDescription>
      </CardHeader>
      <CardContent>
        <div className="flex flex-col gap-4">
          <div className="border-2 border-dashed rounded-lg p-6 text-center hover:bg-gray-50 transition-colors cursor-pointer relative">
            <input
              type="file"
              onChange={handleFileChange}
              accept=".pdf,.docx,.pptx,.csv,.xlsx"
              className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
            />
            <div className="flex flex-col items-center gap-2 text-muted-foreground">
              {file ? (
                <>
                  <FileText className="w-8 h-8 text-blue-500" />
                  <span className="text-sm font-medium text-foreground">{file.name}</span>
                  <span className="text-xs">{(file.size / 1024).toFixed(1)} KB</span>
                </>
              ) : (
                <>
                  <Upload className="w-8 h-8" />
                  <span className="text-sm">Drag & drop or click to select</span>
                </>
              )}
            </div>
          </div>

          {status === "success" && (
            <div className="flex items-center gap-2 text-sm text-green-600 bg-green-50 p-3 rounded-md">
              <CheckCircle className="w-4 h-4" />
              {message}
            </div>
          )}

          {status === "error" && (
            <div className="flex items-center gap-2 text-sm text-red-600 bg-red-50 p-3 rounded-md">
              <AlertCircle className="w-4 h-4" />
              {message}
            </div>
          )}

          <Button 
            onClick={handleUpload} 
            disabled={!file || uploading} 
            className="w-full"
          >
            {uploading ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                Processing...
              </>
            ) : (
              "Upload & Analyze"
            )}
          </Button>
        </div>
      </CardContent>
    </Card>
  )
}
