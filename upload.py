from fastapi import UploadFile, File, APIRouter, HTTPException
from database import supabase

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        file_content = await file.read()

        response = supabase.storage.from_("documents").upload(
            path=file.filename,
            file=file_content,
        )

        return {
            "filename": file.filename,
            "message": "File uploaded successfully to Supabase"
        }

    except Exception as e:
        print("SUPABASE ERROR:", str(e))
        print("ERROR TYPE:", type(e).__name__)