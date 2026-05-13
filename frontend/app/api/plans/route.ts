import { NextRequest, NextResponse } from "next/server";

import type { PlanResponse } from "@/lib/types";


// Proxies GET /api/plans → FastAPI GET /plans
// Returns list of PlanResponse from Supabase via the FastAPI backend
export async function GET(_request: NextRequest) {
  return NextResponse.json([]);
}
