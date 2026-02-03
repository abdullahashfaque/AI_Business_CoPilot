from fastapi import APIRouter, UploadFile, File, HTTPException
from src.data_processing.document_parser import DocumentParser
from src.core.vector_store import vector_store

router = APIRouter()

@router.post("/process-document")
async def process_document(file: UploadFile = File(...)):
    """
    Process an uploaded document, extract text, and index it in VectorDB.
    Supports: .pdf, .docx, .pptx, .csv, .xlsx
    """
    if not file:
        print("ERROR: No file received in analyze endpoint")
        raise HTTPException(status_code=400, detail="No file uploaded")
    
    print(f"Processing file: {file.filename}, Content-Type: {file.content_type}")

    # 1. Parse Document
    result = await DocumentParser.parse_file(file)
    
    if "error" in result:
        print(f"ERROR: Document parsing failed: {result['error']}")
        raise HTTPException(status_code=400, detail=result["error"])
    
    # 2. Add to Vector Store
    if result.get("text"):
        metadata = result.get("metadata", {})
        metadata["filename"] = file.filename
        
        vector_result = await vector_store.add_document(
            text=result["text"],
            metadata=metadata
        )
        result["vector_store"] = vector_result
        
    return result
