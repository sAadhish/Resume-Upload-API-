import logging
from models import Resume
from analyser import analyze_resume
from fastapi import FastAPI,HTTPException
from db_connect import get_connection

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#POST
@app.post("/analyze")
def analyze_resume_api(resume : Resume):

    try :
        logger.info("Received resume for analysis")
        result = analyze_resume(resume.content)
        logger.info(f"Analysis complated :{result}")
        # db Connection
        conn = get_connection()
        cursor = conn.cursor()

        skills =",".join(result["skills_found"])
        score = result["score"]

        cursor.execute(
        "INSERT INTO resumes (content, skills, score) VALUES (%s, %s, %s)",
        (resume.content, skills, score)
    )
        
        conn.commit()
        

        return {
            "status" : "Success",
            "data" : result
        }

    except Exception as e :
        logger.error(f"error analysing resume : {str(e)}")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while analyzing the resume"
        )

    finally:
        cursor.close()
        conn.close()

#GET
@app.get("/resumes")
def get_resumes():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM resumes")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    resumes = []

    for row in rows:
        resumes.append({
            "id": row[0],
            "content": row[1],
            "skills": row[2],
            "score": row[3]
        })

    return resumes

#PUT
@app.put("/resumes/{id}")
def update_resume(id: int, score: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE resumes SET score = %s WHERE id = %s",
        (score, id)
    )

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Resume not found")

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Resume updated"}


#DELETE
@app.delete("/resumes/{id}")
def delete_resume(id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM resumes WHERE id = %s",
        (id,)
    )

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Resume not found")

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Resume deleted"}
