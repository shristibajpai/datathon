from sqlalchemy import Column, Integer, BigInteger, String
from .database import Base


class Crime(Base):
    __tablename__ = "crimes"

    id = Column(BigInteger, primary_key=True, index=True)

    crime_code = Column(String)
    crime_name = Column(String)

    district_1 = Column(BigInteger)
    district_2 = Column(BigInteger)
    district_3 = Column(BigInteger)
    district_4 = Column(BigInteger)
    district_5 = Column(BigInteger)
    district_6 = Column(BigInteger)
    district_7 = Column(BigInteger)
    district_8 = Column(BigInteger)
    district_9 = Column(BigInteger)
    district_10 = Column(BigInteger)
    district_11 = Column(BigInteger)
    district_12 = Column(BigInteger)
    district_13 = Column(BigInteger)
    district_14 = Column(BigInteger)
    district_15 = Column(BigInteger)
    district_16 = Column(BigInteger)
    district_17 = Column(BigInteger)
    district_18 = Column(BigInteger)
    district_19 = Column(BigInteger)
    district_20 = Column(BigInteger)
    district_21 = Column(BigInteger)
    district_22 = Column(BigInteger)
    district_23 = Column(BigInteger)
    district_24 = Column(BigInteger)
    district_25 = Column(BigInteger)
    district_26 = Column(BigInteger)
    district_27 = Column(BigInteger)
    district_28 = Column(BigInteger)
    district_29 = Column(BigInteger)
    district_30 = Column(BigInteger)
    district_31 = Column(BigInteger)
    district_32 = Column(BigInteger)
    district_33 = Column(BigInteger)
    district_34 = Column(BigInteger)
    district_35 = Column(BigInteger)
    district_36 = Column(BigInteger)
    district_37 = Column(BigInteger)
    district_38 = Column(BigInteger)
    district_39 = Column(BigInteger)

    source_file = Column(String)