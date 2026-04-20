from sqlmodel import Session, select
from app.models.job import Job

def test_database_persistence(session: Session):
    # Integration test ensuring model is correctly saved and retrieved from the DB
    job = Job(
        title="Integration Dev",
        description="Write tests.",
        company="TestInc",
        location="Remote"
    )
    session.add(job)
    session.commit()
    
    # Retrieve
    statement = select(Job).where(Job.title == "Integration Dev")
    result = session.exec(statement).first()
    
    assert result is not None
    assert result.company == "TestInc"
    assert result.id is not None
