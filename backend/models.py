from typing import Optional
from pydantic import BaseModel, Field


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
    user_name: str = Field(
        ..., description="Name of the user the plan is generated for"
    )
    goals: str = Field(
        ...,
        description="Primary fitness goal, e.g. 'muscle gain', 'weight loss', 'endurance'",
    )
    fitness_level: str = Field(
        ...,
        description="User's current fitness level: 'beginner', 'intermediate', or 'advanced'",
    )
    weekly_plan: dict[str, DayPlan] = Field(
        ..., description="Mapping of weekday name to the day's workout plan"
    )
    nutrition_plan: NutritionPlan = Field(
        ..., description="Daily nutrition guidelines tailored to the user's goals"
    )
    citations: list[Citation] = Field(
        ..., description="Research sources backing the recommendations in the plan"
    )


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
