import { NextRequest, NextResponse } from "next/server";


// Proxies POST /api/plan → FastAPI POST /plan
// Reads PlanRequest body, forwards to ${API_URL}/plan, returns GeneratedPlan
export async function POST(request: NextRequest) {
  return NextResponse.json({});
}
