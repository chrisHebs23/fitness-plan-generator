"use client";

import { useState } from "react";

import HeroSection from "@/components/HeroSection";
import PlanForm from "@/components/PlanForm";
import LoadingSteps from "@/components/LoadingSteps";
import GeneratedPlanView from "@/components/GeneratedPlanView";
import type { GeneratedPlan } from "@/lib/types";


// Main page — owns top-level state (form / loading / result) and
// orchestrates the four child components.
export default function Page() {
  // state: which view to render (hero | form | loading | result)
  // state: generated plan returned from POST /api/plan
  // handler: submit form → call /api/plan → render result
  return null;
}
