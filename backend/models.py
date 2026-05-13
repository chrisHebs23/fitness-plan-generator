from typing import Optional
from pydantic import BaseModel


# User input for plan generation
class PlanRequest(BaseModel):
    user_name: str
    goals: str  # "muscle gain", "weight loss", "endurance"
    fitness_level: str  # "beginner", "intermediate", "advanced"
    days_per_week: int
    equipment: list[str]
    limitations: Optional[str] = None


# Individual exercise in the plan
class Exercise(BaseModel):
    name: str
    sets: Optional[int] = None
    reps: Optional[str] = None
    duration_minutes: Optional[int] = None
    notes: Optional[str] = None


# Single day in the weekly plan
class DayPlan(BaseModel):
    focus: str
    exercises: list[Exercise]


# Nutrition guidelines
class NutritionPlan(BaseModel):
    daily_calories: Optional[int] = None
    protein_g: Optional[int] = None
    carbs_g: Optional[int] = None
    fat_g: Optional[int] = None
    notes: Optional[str] = None


# Citation linking a claim to a research source
class Citation(BaseModel):
    claim: str
    source: str
    page: Optional[int] = None


# Full generated plan
class GeneratedPlan(BaseModel):
    user_name: str
    goals: str
    fitness_level: str
    weekly_plan: dict[str, DayPlan]
    nutrition_plan: NutritionPlan
    citations: list[Citation]


# What gets stored in Supabase plans table
class PlanCreate(BaseModel):
    user_name: str
    goals: str
    fitness_level: str
    plan: dict  # serialised GeneratedPlan
    created_at: Optional[str] = None


# What gets returned from Supabase
class PlanResponse(BaseModel):
    id: int
    user_name: str
    goals: str
    fitness_level: str
    plan: dict
    created_at: str
