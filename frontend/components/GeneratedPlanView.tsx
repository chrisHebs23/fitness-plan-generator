"use client";

import type { GeneratedPlan } from "@/lib/types";
import ExerciseCard from "./ExerciseCard";
import CitationCard from "./CitationCard";


// GeneratedPlanView — renders the full GeneratedPlan:
//   • weekly_plan grid (one column per day, list of ExerciseCard)
//   • nutrition_plan summary (macros + notes)
//   • citations list (list of CitationCard)
type GeneratedPlanViewProps = {
  plan: GeneratedPlan;
};

export default function GeneratedPlanView({ plan }: GeneratedPlanViewProps) {
  return null;
}
