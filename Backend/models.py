from sqlalchemy import Column, Integer, String, Float

from database import Base

class Challenge(Base):

    __tablename__ = "challenges"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String)

    reward = Column(Float)

    challenge_type = Column(String)

    status = Column(String, default="PENDING")