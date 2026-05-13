"use client";

import { useState } from "react";


// PlanForm — collects fields matching the backend PlanRequest model:
// user_name, goals, fitness_level, days_per_week, equipment[], limitations?
// On submit, calls the parent-provided handler with the request payload.
type PlanFormProps = {
  onSubmit: (request: {
    user_name: string;
    goals: string;
    fitness_level: string;
    days_per_week: number;
    equipment: string[];
    limitations?: string;
  }) => void;
};

export default function PlanForm({ onSubmit }: PlanFormProps) {
  return null;
}
