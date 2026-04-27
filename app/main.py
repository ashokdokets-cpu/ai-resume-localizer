from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
import os
import uvicorn

app = FastAPI(title="AI Resume Localizer")

@app.get("/")
async def root():
    return {"message": "AI Resume Localizer is running!", "status": "active"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/localize")
async def localize_resume(
    resume_file: UploadFile = File(...),
    target_country: str = Form(...),
    job_description: str = Form(None)
):
    """Localize a resume for target country"""
    
    content = await resume_file.read()
    text = content.decode('utf-8', errors='ignore')
    
    localized = f"""
    === LOCALIZED RESUME FOR {target_country.upper()} ===
    
    Original content:
    {text[:500]}
    
    Target country: {target_country}
    Job description: {job_description or "Not provided"}
    """
    
    return JSONResponse({
        "status": "success",
        "target_country": target_country,
        "localized_resume": localized,
        "original_length": len(text)
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
