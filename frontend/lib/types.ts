// TypeScript types that mirror the backend Pydantic models in backend/models.py.
// Keep this file in sync with backend/models.py whenever shapes change.

export interface PlanRequest {
  user_name: string;
  goals: string; // "muscle gain" | "weight loss" | "endurance"
  fitness_level: string; // "beginner" | "intermediate" | "advanced"
  days_per_week: number;
  equipment: string[];
  limitations?: string;
}

export interface Exercise {
  name: string;
  sets?: number;
  reps?: string;
  duration_minutes?: number;
  notes?: string;
}

export interface DayPlan {
  focus: string;
  exercises: Exercise[];
}

export interface NutritionPlan {
  daily_calories?: number;
  protein_g?: number;
  carbs_g?: number;
  fat_g?: number;
  notes?: string;
}

export interface Citation {
  claim: string;
  source: string;
  page?: number;
}

export interface GeneratedPlan {
  user_name: string;
  goals: string;
  fitness_level: string;
  weekly_plan: Record<string, DayPlan>;
  nutrition_plan: NutritionPlan;
  citations: Citation[];
}

export interface PlanResponse {
  id: number;
  user_name: string;
  goals: string;
  fitness_level: string;
  plan: GeneratedPlan;
  created_at: string;
}
