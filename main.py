from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Cricket Events API")

# ====================================================
# 1. DATA SCHEMAS 
# ====================================================

class ExtrasSummary(BaseModel):
    wides: int
    no_balls: int
    byes: int
    leg_byes: int
    total: int

class WicketEvent(BaseModel):
    over: float
    batter: str
    bowler: str
    dismissal_type: str

class WarningEvent(BaseModel):
    team: str
    player: str
    reason: str
    over: float

class DisciplineReport(BaseModel):
    # FIXED: Removed top-level team/player fields. 
    # They live inside the WarningEvent objects within this list!
    warnings: List[WarningEvent]
    slow_over_rate_penalties: int


# ====================================================
# 2. MOCK DATA 
# ====================================================

mock_extras = ExtrasSummary(
    wides=6, 
    no_balls=2, 
    byes=4, 
    leg_byes=7, 
    total=19
)

mock_wickets = WicketEvent(over=5.2, batter="Navjot Singh Sidhu", bowler="Usain Bolt", dismissal_type="caught")
mock_wickets2 = WicketEvent(over=10.6, batter="Vaibhav Suryawanshi", bowler="Mitchell Starc", dismissal_type="bowled")

# Nest individual elements into a single list collection
mock_wickets_list = [mock_wickets, mock_wickets2]

mock_discipline = DisciplineReport(
    warnings=[
        WarningEvent(
            team="India", 
            player="Virat Kohli", 
            reason="Fighting with umpire because of wrong decision", 
            over=20.5
        )
    ],
    slow_over_rate_penalties=1
)


# ====================================================
# 3. ROUTE ENDPOINTS
# ====================================================

# EndPoint 1: Extras Summary API
@app.get("/api/events/extras-summary", response_model=ExtrasSummary)
def get_extras_summary():
    return mock_extras


# EndPoint 2: Wicket Log API
@app.get("/api/events/wicket-log", response_model=List[WicketEvent])
def get_wicket_log():
    return mock_wickets_list


# EndPoint 3: Discipline Report API
@app.get("/api/events/discipline-report", response_model=DisciplineReport)
def get_discipline_report():
    return mock_discipline